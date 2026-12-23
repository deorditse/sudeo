"""Disposable hosted-CI stack. Synthetic Telegram only; not persistent hosting."""

import argparse
import ipaddress
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

TOKEN = "123456789:SYNTHETIC_NOT_A_REAL_TELEGRAM_TOKEN"
ROOT = Path(__file__).resolve().parents[1]


def docker(*args):
    return subprocess.run(
        ["docker", *args], check=True, capture_output=True, text=True, timeout=90
    ).stdout.strip()


def cleanup(containers, volume, network):
    commands = [("rm", "--force", name) for name in reversed(containers)]
    if volume:
        commands.append(("volume", "rm", volume))
    if network:
        commands.append(("network", "rm", network))
    failures = []
    for command in commands:
        try:
            docker(*command)
        except subprocess.CalledProcessError as error:
            message = (error.stderr or "").lower()
            if not any(
                text in message
                for text in ("no such container", "no such volume", "no such network")
            ):
                failures.append(command[-1])
        except (OSError, subprocess.TimeoutExpired):
            failures.append(command[-1])
    if failures:
        raise RuntimeError("Scoped cleanup failed: " + ", ".join(failures))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    if (
        not re.fullmatch(r"[a-f0-9]{40}", args.revision)
        or os.environ.get("GITHUB_ACTIONS") != "true"
        or os.environ.get("RUNNER_ENVIRONMENT") != "github-hosted"
        or os.environ.get("GITHUB_REPOSITORY") != "deorditse/sudeo"
        or os.environ.get("GITHUB_SHA") != args.revision
    ):
        parser.error("hosted SUDEO CI only; exact tested revision required")
    images = {app: f"sudeo-{app}-test:{args.revision}" for app in ("frontend", "backend", "bot")}
    image_ids = {}
    for app, image in images.items():
        info = json.loads(docker("image", "inspect", image))[0]
        labels = info["Config"].get("Labels") or {}
        if (
            labels.get("ru.sudeo.project") != f"sudeo-{app}"
            or labels.get("org.opencontainers.image.revision") != args.revision
            or info["Config"].get("User") != "10001:10001"
        ):
            raise RuntimeError("Image identity or non-root configuration mismatch")
        image_ids[app] = info["Id"]
    scope = "sudeo-stack-ci-" + uuid.uuid4().hex[:12]
    network, volume = scope + "-net", scope + "-data"
    containers = []
    network_created = volume_created = False
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def start(app, image, *extra):
        name = scope + "-" + app
        containers.append(name)
        docker(
            "run",
            "--detach",
            "--name",
            name,
            "--label",
            "ru.sudeo.project=sudeo-test-stack",
            "--network",
            network,
            "--read-only",
            "--tmpfs",
            "/tmp:rw,noexec,nosuid,size=32m,uid=10001,gid=10001",
            "--cap-drop",
            "ALL",
            "--security-opt",
            "no-new-privileges",
            "--memory",
            "256m",
            "--pids-limit",
            "128",
            *extra,
            image,
        )
        return name

    def origin(name, port):
        try:
            address = docker(
                "inspect",
                "--format",
                f'{{{{with index .NetworkSettings.Networks "{network}"}}}}{{{{.IPAddress}}}}{{{{end}}}}',
                name,
            )
        except subprocess.CalledProcessError as error:

            def diagnostic_state(*args):
                try:
                    return json.loads(docker(*args))
                except (OSError, ValueError, subprocess.SubprocessError) as failure:
                    return {"unavailable": type(failure).__name__}

            container_state = diagnostic_state(
                "inspect",
                "--format",
                '{"status":{{json .State.Status}},"exit":{{.State.ExitCode}},'
                '"ports":{{json .NetworkSettings.Ports}},'
                '"bindings":{{json .HostConfig.PortBindings}}}',
                name,
            )
            network_state = diagnostic_state(
                "network",
                "inspect",
                "--format",
                '{"internal":{{.Internal}},"driver":{{json .Driver}},"options":{{json .Options}}}',
                network,
            )
            print(
                json.dumps(
                    {
                        "diagnostic": "address-discovery-failed",
                        "container_state": container_state,
                        "network_state": network_state,
                        "error": (error.stderr or "")[:1000],
                    }
                ),
                flush=True,
            )
            raise
        try:
            address = ipaddress.IPv4Address(address)
        except ipaddress.AddressValueError:
            raise RuntimeError("Invalid test container address") from None
        if not any(
            address in ipaddress.IPv4Network(subnet)
            for subnet in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")
        ):
            raise RuntimeError("Non-private test container address")
        return f"http://{address}:{port}"

    def get(url):
        with opener.open(url, timeout=2) as response:
            return response.status, response.read()

    def wait_get(url):
        for _ in range(120):
            try:
                status, body = get(url)
                if status == 200:
                    return body
            except (OSError, urllib.error.URLError):
                pass
            time.sleep(0.25)
        raise RuntimeError("Test service did not become ready")

    try:
        network_created = True
        docker(
            "network",
            "create",
            "--internal",
            "--label",
            "ru.sudeo.project=sudeo-test-stack",
            network,
        )
        volume_created = True
        docker("volume", "create", "--label", "ru.sudeo.project=sudeo-test-stack", volume)
        fixture = scope + "-fixture"
        containers.append(fixture)
        docker(
            "run",
            "--detach",
            "--name",
            fixture,
            "--label",
            "ru.sudeo.project=sudeo-test-stack",
            "--network",
            network,
            "--network-alias",
            "telegram-fixture",
            "--read-only",
            "--cap-drop",
            "ALL",
            "--security-opt",
            "no-new-privileges",
            "--memory",
            "128m",
            "--pids-limit",
            "64",
            "--no-healthcheck",
            "--entrypoint",
            "/opt/app/.venv/bin/python",
            "--mount",
            f"type=bind,source={ROOT / 'backend/external/tg_bot/tests/telegram_fixture.py'},target=/fixture.py,readonly",
            images["bot"],
            "/fixture.py",
        )
        fixture_origin = origin(fixture, 8081)
        wait_get(fixture_origin + "/__test/state")
        frontend = start("frontend", images["frontend"])
        backend = start(
            "backend",
            images["backend"],
            "--mount",
            f"type=volume,source={volume},target=/var/lib/sudeo",
            "--env",
            "SUDEO_ALLOWED_ORIGINS=https://qa.example.invalid",
            "--env",
            "SUDEO_SMTP_HOST=127.0.0.1",
            "--env",
            "SUDEO_SMTP_PORT=9",
            "--env",
            "SUDEO_SMTP_MODE=starttls",
            "--env",
            "SUDEO_MAIL_FROM=noreply@example.invalid",
        )
        bot = start(
            "bot",
            images["bot"],
            "--env",
            f"TELEGRAM_BOT_TOKEN={TOKEN}",
            "--env",
            "SUDEO_BOT_TEST_MODE=true",
            "--env",
            "SUDEO_BOT_API_ORIGIN=http://telegram-fixture:8081",
        )
        front_origin = origin(frontend, 8080)
        wait_get(front_origin + "/healthz")
        for path in ("/", "/contacts/"):
            html = wait_get(front_origin + path).decode()
            if "<html" not in html or "<h1" not in html:
                raise RuntimeError("Built frontend route missing")
        try:
            get(front_origin + "/__missing_ci_route")
        except urllib.error.HTTPError as error:
            if error.code != 404:
                raise
        else:
            raise RuntimeError("Unknown frontend route did not return404")
        wait_get(origin(backend, 8000) + "/health/ready")
        for _ in range(120):
            state = json.loads(wait_get(fixture_origin + "/__test/state"))
            if state["sent"]:
                break
            time.sleep(0.25)
        if state["sent"] != [{"chat_id": 42, "text": "Привет всем"}]:
            raise RuntimeError("Synthetic Telegram greeting mismatch")
        for name in (frontend, backend, bot):
            for _ in range(120):
                status = docker("inspect", "--format", "{{.State.Health.Status}}", name)
                if status == "healthy":
                    break
                time.sleep(0.25)
            else:
                raise RuntimeError("Application image healthcheck failed")
            if docker("exec", name, "id", "-u") != "10001":
                raise RuntimeError("Application running as unexpected UID")
        docker("stop", "--time", "15", bot)
        if docker("inspect", "--format", "{{.State.ExitCode}}", bot) != "0":
            raise RuntimeError("Bot did not shut down cleanly")
        receipt = {
            "revision": args.revision,
            "images": image_ids,
            "three_application_containers_healthy": True,
            "frontend_routes_and_404": True,
            "synthetic_telegram_greeting": True,
            "bot_graceful_shutdown": True,
            "real_telegram_delivery": False,
            "persistent_hosting": False,
        }
    finally:
        cleanup(
            containers, volume if volume_created else None, network if network_created else None
        )
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()
