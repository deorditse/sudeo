import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BOT = Path(__file__).resolve().parents[1]


def test_stack_smoke_rejects_non_hosted_context_before_docker():
    import os
    import subprocess
    import sys

    script = ROOT / "ci-cd/test_stack.py"
    assert script.exists(), "Hosted test stack smoke is missing"
    result = subprocess.run(
        [sys.executable, str(script), "--revision", "a" * 40],
        env={**os.environ, "GITHUB_ACTIONS": "false"},
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2
    assert "hosted SUDEO CI only" in result.stderr


def load_stack_module():
    import importlib.util

    spec = importlib.util.spec_from_file_location("sudeo_test_stack", ROOT / "ci-cd/test_stack.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_cleanup_attempts_all_scoped_resources_after_one_failure(monkeypatch):
    import subprocess

    import pytest

    module = load_stack_module()
    calls = []

    def fake_docker(*args):
        calls.append(args)
        if args == ("rm", "--force", "sudeo-test-a"):
            raise subprocess.CalledProcessError(1, args, stderr="Synthetic cleanup failure")
        return ""

    monkeypatch.setattr(module, "docker", fake_docker)
    with pytest.raises(RuntimeError, match="Scoped cleanup failed"):
        module.cleanup(["sudeo-test-a", "sudeo-test-b"], "sudeo-data", "sudeo-net")
    assert ("rm", "--force", "sudeo-test-b") in calls
    assert ("volume", "rm", "sudeo-data") in calls
    assert ("network", "rm", "sudeo-net") in calls


def test_partial_fixture_create_is_included_in_cleanup(monkeypatch):
    import json
    import sys

    import pytest

    module = load_stack_module()
    calls = []
    revision = "a" * 40
    for key, value in {
        "GITHUB_ACTIONS": "true",
        "RUNNER_ENVIRONMENT": "github-hosted",
        "GITHUB_REPOSITORY": "deorditse/sudeo",
        "GITHUB_SHA": revision,
    }.items():
        monkeypatch.setenv(key, value)

    def fake_docker(*args):
        calls.append(args)
        if args[:2] == ("image", "inspect"):
            app = args[2].split(":")[0].removeprefix("sudeo-").removesuffix("-test")
            return json.dumps(
                [
                    {
                        "Id": "synthetic",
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
        if args[0] == "run":
            raise RuntimeError("Synthetic partial create")
        return ""

    monkeypatch.setattr(module, "docker", fake_docker)
    monkeypatch.setattr(sys, "argv", ["test_stack.py", "--revision", revision])
    with pytest.raises(RuntimeError, match="Synthetic partial create"):
        module.main()
    run = next(c for c in calls if c[0] == "run")
    attempted_name = run[run.index("--name") + 1]
    assert ("rm", "--force", attempted_name) in calls


def test_bot_image_is_locked_non_root_and_secret_free():
    dockerfile = BOT / "Dockerfile"
    assert dockerfile.exists(), "Bot image is missing"
    text = dockerfile.read_text()
    assert "uv sync --frozen --no-dev --no-editable" in text
    assert "USER 10001:10001" in text and "HEALTHCHECK" in text
    assert "sudeo_bot.runtime" in text and "org.opencontainers.image.revision" in text
    assert "TELEGRAM_BOT_TOKEN" not in text
    assert "COPY . " not in text
    assert "**" in (BOT / ".dockerignore").read_text().splitlines()


def test_frontend_image_serves_static_routes_as_non_root():
    dockerfile = ROOT / "frontend/Dockerfile"
    assert dockerfile.exists(), "Frontend image is missing"
    text = dockerfile.read_text()
    assert re.search(r"FROM node:22-bookworm-slim@sha256:[a-f0-9]{64}", text)
    assert re.search(r"FROM nginx:stable-alpine@sha256:[a-f0-9]{64}", text)
    assert "npm ci" in text and "npm run build" in text
    assert "USER 10001:10001" in text and "EXPOSE 8080" in text
    assert "HEALTHCHECK" in text and "org.opencontainers.image.revision" in text
    nginx = (ROOT / "frontend/ci-cd/nginx.conf").read_text()
    assert "listen 8080" in nginx
    assert "try_files $uri $uri/ =404" in nginx
    assert "error_page 404 /404.html" in nginx
    assert "location = /healthz" in nginx


def test_ci_packages_three_application_stack_without_pages_or_real_secrets():
    workflow = (ROOT / ".github/workflows/deploy.yml").read_text()
    assert "  verify-bot:" in workflow
    assert "  verify-test-stack:" in workflow
    job = workflow.split("  verify-test-stack:", 1)[1].split("\n  deploy:", 1)[0]
    for path in (
        "frontend/Dockerfile",
        "backend/Dockerfile",
        "backend/external/tg_bot/Dockerfile",
        "ci-cd/test_stack.py",
    ):
        assert path in job
    assert "secrets." not in job
    assert "needs: [verify, verify-backend-image, verify-bot]" in workflow
    assert "actions/deploy-pages@" not in workflow
    assert "sudeo-test-stack-${{ github.sha }}" in job
