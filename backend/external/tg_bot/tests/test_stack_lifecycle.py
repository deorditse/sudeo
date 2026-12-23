"""Control-flow unit tests only: all Docker and HTTP calls are synthetic stubs."""

import io
import json
import subprocess
import sys
import urllib.error

import pytest
from test_images import load_stack_module


def simulated_stack(monkeypatch, *, cleanup_failure=False):
    module = load_stack_module()
    revision = "a" * 40
    calls = []
    for key, value in {
        "GITHUB_ACTIONS": "true",
        "RUNNER_ENVIRONMENT": "github-hosted",
        "GITHUB_REPOSITORY": "deorditse/sudeo",
        "GITHUB_SHA": revision,
    }.items():
        monkeypatch.setenv(key, value)
    monkeypatch.setattr(sys, "argv", ["test_stack.py", "--revision", revision])

    def fake_docker(*args):
        calls.append(args)
        if args[:2] == ("image", "inspect"):
            app = args[2].split(":")[0].removeprefix("sudeo-").removesuffix("-test")
            return json.dumps(
                [
                    {
                        "Id": f"synthetic-{app}",
                        "Config": {
                            "User": "10001:10001",
                            "Labels": {
                                "ru.sudeo.project": f"sudeo-{app}",
                                "org.opencontainers.image.revision": revision,
                            },
                        },
                    }
                ]
            )
        if args[0] == "port":
            return "127.0.0.1:12345"
        if args[0] == "inspect":
            return "healthy" if "Health" in args[2] else "0"
        if args[0] == "exec":
            return "10001"
        if cleanup_failure and args[:2] == ("rm", "--force") and args[2].endswith("-bot"):
            raise subprocess.CalledProcessError(1, args, stderr="Synthetic cleanup failure")
        return ""

    class Response(io.BytesIO):
        status = 200

    class SyntheticHTTP:
        def open(self, url, timeout):
            if url.endswith("/__missing_ci_route"):
                raise urllib.error.HTTPError(url, 404, "Synthetic not found", {}, None)
            if url.endswith("/__test/state"):
                return Response(
                    json.dumps({"sent": [{"chat_id": 42, "text": "Привет всем"}]}).encode()
                )
            return Response(b"<html><h1>Synthetic application check</h1></html>")

    monkeypatch.setattr(module, "docker", fake_docker)
    monkeypatch.setattr(module.urllib.request, "build_opener", lambda *args: SyntheticHTTP())
    return module, calls


def test_failed_cleanup_cannot_emit_success_receipt(monkeypatch, capsys):
    module, calls = simulated_stack(monkeypatch, cleanup_failure=True)
    with pytest.raises(RuntimeError, match="Scoped cleanup failed"):
        module.main()
    assert capsys.readouterr().out == ""
    assert any(call[:2] == ("network", "rm") for call in calls)


def test_successful_cleanup_retains_exact_image_ids(monkeypatch, capsys):
    module, calls = simulated_stack(monkeypatch)
    module.main()
    receipt = json.loads(capsys.readouterr().out)
    assert receipt["images"] == {app: f"synthetic-{app}" for app in ("frontend", "backend", "bot")}
    assert receipt["real_telegram_delivery"] is False
    assert receipt["persistent_hosting"] is False
    assert calls[-1][:2] == ("network", "rm")


@pytest.mark.parametrize("resource", ["network", "volume"])
def test_partial_infrastructure_create_is_cleaned_up(monkeypatch, resource, capsys):
    module, calls = simulated_stack(monkeypatch)
    original = module.docker

    def fail_create(*args):
        if args[:2] == (resource, "create"):
            calls.append(args)
            raise RuntimeError("Synthetic partial infrastructure create")
        return original(*args)

    monkeypatch.setattr(module, "docker", fail_create)
    with pytest.raises(RuntimeError, match="Synthetic partial infrastructure create"):
        module.main()
    create = next(call for call in calls if call[:2] == (resource, "create"))
    assert (resource, "rm", create[-1]) in calls
    assert calls[-1][:2] == ("network", "rm")
    assert capsys.readouterr().out == ""


def test_cleanup_timeout_does_not_skip_other_resources(monkeypatch):
    module = load_stack_module()
    calls = []

    def fake_docker(*args):
        calls.append(args)
        if args == ("rm", "--force", "synthetic-first"):
            raise subprocess.TimeoutExpired("synthetic-docker", 90)
        return ""

    monkeypatch.setattr(module, "docker", fake_docker)
    with pytest.raises(RuntimeError, match="Scoped cleanup failed: synthetic-first"):
        module.cleanup(["synthetic-next", "synthetic-first"], "synthetic-data", "synthetic-net")
    assert calls == [
        ("rm", "--force", "synthetic-first"),
        ("rm", "--force", "synthetic-next"),
        ("volume", "rm", "synthetic-data"),
        ("network", "rm", "synthetic-net"),
    ]
