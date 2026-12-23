"""Control-flow unit tests only: all Docker and HTTP calls are synthetic stubs."""

import io
import json
import subprocess
import sys
import urllib.error
from urllib.parse import urlsplit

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
            if ".NetworkSettings.Networks" in args[2]:
                return "172.20.0.2"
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


def test_missing_address_reports_safe_state_before_cleanup(monkeypatch, capsys):
    module, calls = simulated_stack(monkeypatch)
    original = module.docker

    def missing_port(*args):
        if args[0] == "inspect" and ".NetworkSettings.Networks" in args[2]:
            calls.append(args)
            raise subprocess.CalledProcessError(1, args, stderr="Synthetic address lookup failed")
        if args[0] == "inspect" and ".State.Status" in args[2]:
            calls.append(args)
            return json.dumps({"status": "running", "exit": 0, "ports": {}, "bindings": {}})
        if args[:2] == ("network", "inspect"):
            calls.append(args)
            return json.dumps({"internal": True, "driver": "bridge", "options": {}})
        return original(*args)

    monkeypatch.setattr(module, "docker", missing_port)
    with pytest.raises(subprocess.CalledProcessError):
        module.main()
    output = capsys.readouterr().out
    assert output, "Port failure did not preserve the diagnostic state"
    diagnostic = json.loads(output)
    assert diagnostic["diagnostic"] == "address-discovery-failed"
    assert diagnostic["container_state"]["status"] == "running"
    assert diagnostic["network_state"]["internal"] is True
    assert "address lookup failed" in diagnostic["error"]
    assert "three_application_containers_healthy" not in diagnostic
    assert all(".Config.Env" not in str(call) for call in calls)
    assert calls[-1][:2] == ("network", "rm")


def test_failed_diagnostic_preserves_original_address_failure(monkeypatch, capsys):
    module, calls = simulated_stack(monkeypatch)
    original = module.docker
    port_error = subprocess.CalledProcessError(1, ["port"], stderr="No public port")

    def failed_inspect(*args):
        if args[0] == "inspect" and ".NetworkSettings.Networks" in args[2]:
            raise port_error
        if args[0] == "inspect" and ".State.Status" in args[2]:
            raise subprocess.TimeoutExpired(["inspect"], 90)
        if args[:2] == ("network", "inspect"):
            return "invalid JSON"
        return original(*args)

    monkeypatch.setattr(module, "docker", failed_inspect)
    with pytest.raises(subprocess.CalledProcessError) as raised:
        module.main()
    assert raised.value is port_error
    diagnostic = json.loads(capsys.readouterr().out)
    assert diagnostic["container_state"] == {"unavailable": "TimeoutExpired"}
    assert diagnostic["network_state"] == {"unavailable": "JSONDecodeError"}
    assert calls[-1][:2] == ("network", "rm")


def test_internal_stack_needs_no_published_ports(monkeypatch, capsys):
    module, calls = simulated_stack(monkeypatch)
    original = module.docker
    opener = module.urllib.request.build_opener()
    urls = []

    def internal_only(*args):
        assert "--publish" not in args, "Internal networks do not support host port mapping"
        assert args[0] != "port", "No host port exists on this internal network"
        return original(*args)

    class ObservedHTTP:
        def open(self, url, timeout):
            urls.append(url)
            return opener.open(url, timeout)

    monkeypatch.setattr(module, "docker", internal_only)
    monkeypatch.setattr(module.urllib.request, "build_opener", lambda *args: ObservedHTTP())
    module.main()
    receipt = json.loads(capsys.readouterr().out)
    assert receipt["three_application_containers_healthy"] is True
    network = next(call for call in calls if call[:2] == ("network", "create"))
    assert "--internal" in network
    assert all(
        call[call.index("--network") + 1] == network[-1] for call in calls if call[0] == "run"
    )
    assert {urlsplit(url).hostname for url in urls} == {"172.20.0.2"}
    assert {urlsplit(url).port for url in urls} == {8080, 8000, 8081}


@pytest.mark.parametrize("address", ["8.8.8.8", "127.0.0.1", "169.254.1.1", "0.0.0.0", "", "::1"])
def test_invalid_container_address_is_rejected_before_http(monkeypatch, address, capsys):
    module, calls = simulated_stack(monkeypatch)
    original = module.docker

    def invalid_address(*args):
        if args[0] == "inspect" and ".NetworkSettings.Networks" in args[2]:
            calls.append(args)
            return address
        return original(*args)

    class NoHTTP:
        def open(self, url, timeout):
            raise AssertionError("HTTP must not run for an invalid container address")

    monkeypatch.setattr(module, "docker", invalid_address)
    monkeypatch.setattr(module.urllib.request, "build_opener", lambda *args: NoHTTP())
    with pytest.raises(RuntimeError, match="container address"):
        module.main()
    assert calls[-1][:2] == ("network", "rm")
    assert capsys.readouterr().out == ""
