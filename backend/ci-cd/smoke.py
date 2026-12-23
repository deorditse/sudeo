"""Disposable CI image acceptance. Never points at production or sends external mail."""

import argparse
import json
import re
import subprocess
import time
import urllib.error
import urllib.request
import uuid


def docker(*args):
    return subprocess.run(
        ["docker", *args], check=True, capture_output=True, text=True, timeout=60
    ).stdout.strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", required=True)
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[a-f0-9]{40}", args.revision) or args.image != (
        "sudeo-backend-test:" + args.revision
    ):
        parser.error("expected sudeo-backend-test:<40 lowercase hex SHA> and matching revision")
    labels = json.loads(
        docker("image", "inspect", "--format", "{{json .Config.Labels}}", args.image)
    )
    if (
        labels.get("ru.sudeo.project") != "sudeo-backend"
        or labels.get("org.opencontainers.image.revision") != args.revision
    ):
        raise RuntimeError("Image provenance mismatch")
    image_id = docker("image", "inspect", "--format", "{{.Id}}", args.image)
    name = "sudeo-backend-ci-" + uuid.uuid4().hex[:12]
    volume = name + "-data"
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    container_created = volume_created = False

    def start():
        nonlocal container_created
        docker(
            "run",
            "--detach",
            "--name",
            name,
            "--label",
            "ru.sudeo.project=sudeo-backend-ci",
            "--read-only",
            "--tmpfs",
            "/tmp:rw,noexec,nosuid,size=16m",
            "--cap-drop",
            "ALL",
            "--security-opt",
            "no-new-privileges",
            "--mount",
            f"type=volume,source={volume},target=/var/lib/sudeo",
            "--publish",
            "127.0.0.1::8000",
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
            args.image,
        )
        container_created = True
        address = docker("port", name, "8000/tcp")
        if not re.fullmatch(r"127\.0\.0\.1:[0-9]+", address):
            raise RuntimeError("Smoke origin is not loopback-only")
        origin = "http://" + address
        for _ in range(120):
            try:
                with opener.open(origin + "/health/ready", timeout=2) as response:
                    if response.status == 200:
                        break
            except (OSError, urllib.error.URLError):
                pass
            time.sleep(0.25)
        else:
            raise RuntimeError("Image did not become ready")
        if docker("exec", name, "id", "-u") != "10001":
            raise RuntimeError("Image is not running as the application user")
        return origin

    def submit(origin):
        body = json.dumps(
            {
                "name": "Synthetic Container QA",
                "contact": "qa@example.invalid",
                "service": "crm",
                "task": "Container persistence verification only.",
                "page": "/contacts",
                "submittedAt": "2026-12-21T00:00:00Z",
                "utm": {"source": None, "medium": None, "campaign": None},
            }
        ).encode()
        request = urllib.request.Request(
            origin + "/api/enquiries",
            data=body,
            headers={"Content-Type": "application/json", "Idempotency-Key": "container-qa-0001"},
        )
        with opener.open(request, timeout=5) as response:
            receipt = json.load(response)
            if response.status != 201 or receipt.get("durable") is not True:
                raise RuntimeError("Image did not durably accept enquiry")
            return receipt

    try:
        docker("volume", "create", "--label", "ru.sudeo.project=sudeo-backend-ci", volume)
        volume_created = True
        origin = start()
        first = submit(origin)
        docker("stop", "--time", "15", name)
        docker("rm", name)
        container_created = False
        origin = start()
        second = submit(origin)
        if not first.get("id") or first["id"] != second.get("id"):
            raise RuntimeError("Enquiry or idempotency did not survive container replacement")
        print(
            json.dumps(
                {
                    "image_id": image_id,
                    "revision": args.revision,
                    "uid": 10001,
                    "ready": True,
                    "durable_receipt": True,
                    "replacement_persistence": True,
                    "external_mail_sent": False,
                }
            )
        )
    finally:
        if container_created:
            docker("rm", "--force", name)
        if volume_created:
            docker("volume", "rm", volume)


if __name__ == "__main__":
    main()
