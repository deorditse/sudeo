import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_backend_image_is_non_root_locked_and_has_persistent_health_contract():
    dockerfile = ROOT / "Dockerfile"
    assert dockerfile.exists(), "Backend Dockerfile has not been implemented"
    text = dockerfile.read_text()
    assert re.search(r"FROM python:3\.13-slim@sha256:[a-f0-9]{64} AS build", text)
    assert "uv sync --frozen --no-dev --no-editable" in text
    assert "USER 10001:10001" in text
    assert "HEALTHCHECK" in text and "/health/ready" in text
    assert "SUDEO_DATABASE_PATH=/var/lib/sudeo/enquiries.sqlite3" in text
    assert 'VOLUME ["/var/lib/sudeo"]' in text
    assert "app.api.api:create_app" in text
    assert "org.opencontainers.image.revision" in text
    assert "SUDEO_SMTP_PASSWORD" not in text
    assert "COPY . " not in text
    ignored = (ROOT / ".dockerignore").read_text().splitlines()
    assert "**" in ignored
    for required in ("!pyproject.toml", "!uv.lock", "!README.md", "!src/", "!src/**"):
        assert required in ignored


def test_image_smoke_rejects_unscoped_image_before_touching_docker():
    import subprocess
    import sys

    script = ROOT / "ci-cd" / "smoke.py"
    assert script.exists(), "Container smoke is not implemented"
    result = subprocess.run(
        [sys.executable, str(script), "--image", "foreign:latest", "--revision", "bad"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2
    assert "expected sudeo-backend-test:<40 lowercase hex SHA>" in result.stderr


def test_ci_requires_real_image_smoke_before_packaging_three_images():
    workflow = (ROOT.parent / ".github/workflows/deploy.yml").read_text()
    assert "  verify-backend-image:" in workflow, "Container verification CI stage is missing"
    image_job = re.split(
        r"\n {2}[A-Za-z0-9_-]+:\n", workflow.split("  verify-backend-image:", 1)[1], maxsplit=1
    )[0]
    assert "needs: [verify-backend]" in image_job
    assert "docker build" in image_job and "backend/Dockerfile" in image_job
    assert "backend/ci-cd/smoke.py" in image_job
    assert "docker save" in image_job and "actions/upload-artifact@" in image_job
    assert "pull_request" not in image_job
    assert "secrets." not in image_job
    assert "needs: [verify, verify-backend-image, verify-bot]" in workflow
    assert "actions/deploy-pages@" not in workflow
    assert "actions/configure-pages@" not in workflow
    assert "actions/upload-pages-artifact@" not in workflow
    assert "pages: write" not in workflow
    assert "id-token: write" not in workflow
    assert "sudeo-test-stack-${{ github.sha }}" in workflow
