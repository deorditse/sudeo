import importlib

import pytest
from fastapi.testclient import TestClient


def test_reference_factory_serves_durable_enquiry_from_new_owned_layers(tmp_path, payload):
    try:
        factory = importlib.import_module("app.api.api").create_app
        store_type = importlib.import_module("infrastructure.persistence.enquiries").SqliteStore
    except ModuleNotFoundError:
        pytest.fail("Reference app/domain/infrastructure/common runtime is not implemented")
    store = store_type(tmp_path / "reference.sqlite3")
    with TestClient(factory(store=store, development=True)) as client:
        response = client.post(
            "/api/v1/enquiries", json=payload, headers={"Idempotency-Key": "reference-qa-0001"}
        )
        assert client.get("/health/ready").status_code == 200
    assert response.status_code == 201
    assert response.json()["durable"] is True
    assert store.counts() == {"enquiries": 1, "outbox": 1}


def test_reference_settings_are_typed_data_not_mail_adapters(tmp_path):
    from pydantic import BaseModel

    from common.config.settings.models import Settings

    settings = Settings.from_mapping(
        {
            "SUDEO_ENV": "development",
            "SUDEO_DATABASE_PATH": str(tmp_path / "typed.sqlite3"),
            "SUDEO_ALLOWED_ORIGINS": "http://localhost:5173",
            "SUDEO_SMTP_HOST": "127.0.0.1",
            "SUDEO_SMTP_MODE": "plain",
            "SUDEO_ALLOW_INSECURE_LOOPBACK": "true",
            "SUDEO_MAIL_FROM": "noreply@example.invalid",
        }
    )
    assert isinstance(settings, BaseModel), "Settings must be typed Pydantic data"
    assert not hasattr(settings.enquiries.smtp, "send"), "settings must not contain adapters"


def test_configuration_loader_preserves_injected_environment_over_dev_dotenv(tmp_path):
    try:
        load_settings = importlib.import_module("common.config.settings.loader").load_settings
    except ModuleNotFoundError:
        pytest.fail("Reference TOML/dotenv/environment loader is not implemented")
    dotenv = tmp_path / "development.env"
    dotenv.write_text("SUDEO_SMTP_PORT=2025\n")
    env = {
        "SUDEO_ENV": "development",
        "SUDEO_DATABASE_PATH": str(tmp_path / "config.sqlite3"),
        "SUDEO_ALLOWED_ORIGINS": "http://localhost:5173",
        "SUDEO_SMTP_HOST": "127.0.0.1",
        "SUDEO_SMTP_PORT": "1025",
        "SUDEO_MAIL_FROM": "noreply@example.invalid",
    }
    settings = load_settings(environment=env, dotenv_path=dotenv)
    assert settings.enquiries.smtp.port == 1025
    assert settings.enquiries.smtp.mode == "starttls"
    assert env["SUDEO_SMTP_PORT"] == "1025"
    with pytest.raises(ValueError, match="dotenv"):
        load_settings(environment={**env, "SUDEO_ENV": "production"}, dotenv_path=dotenv)


def test_legacy_runtime_namespace_is_retired_after_new_factory_works():
    from pathlib import Path

    source = Path(__file__).resolve().parents[1] / "src"
    assert not list((source / "sudeo_backend").rglob("*.py")), "Legacy runtime must be migrated"


def test_guarded_cli_and_single_version_source():
    import importlib.metadata
    import os
    import subprocess
    import sys
    from pathlib import Path

    try:
        service_version = importlib.import_module("app.version").service_version
    except ModuleNotFoundError:
        pytest.fail("Version must come from the installed project distribution")
    assert service_version() == importlib.metadata.version("sudeo-backend")
    source = Path(__file__).resolve().parents[1] / "src"
    env = {**os.environ, "PYTHONPATH": str(source)}
    result = subprocess.run(
        [sys.executable, "-m", "app.run", "--help"], env=env, capture_output=True, text=True
    )
    assert result.returncode == 0
    assert "--port" in result.stdout


def test_distribution_targets_all_reference_layers_and_primary_python():
    import tomllib
    from pathlib import Path

    project = Path(__file__).resolve().parents[1]
    data = tomllib.loads((project / "pyproject.toml").read_text())
    assert set(data["tool"]["hatch"]["build"]["targets"]["wheel"]["packages"]) == {
        "src/app",
        "src/domain",
        "src/infrastructure",
        "src/common",
    }, "Wheel must include every owned reference layer"
    assert (project / ".python-version").read_text().strip() == "3.13"
    makefile = (project / "Makefile").read_text()
    assert "pytest" in makefile and "test:" in makefile


@pytest.mark.parametrize("bad_id", ["qa-reference-123", "private@example.invalid"])
def test_errors_use_reference_envelope_without_echoing_input(tmp_path, payload, bad_id):
    from app.api.api import create_app
    from infrastructure.persistence.enquiries import SqliteStore

    with TestClient(create_app(store=SqliteStore(tmp_path / "errors.sqlite3"))) as client:
        response = client.post(
            "/api/enquiries",
            json={**payload, "contact": "private-contact-value"},
            headers={"Idempotency-Key": "error-qa-0001", "X-Request-ID": bad_id},
        )
    assert response.status_code == 422
    body = response.json()
    assert body.get("success") is False, "Errors need the reference structured envelope"
    assert body["error"]["code"] == "invalid_enquiry"
    assert body["service"] == "sudeo-backend" and body["status"] == 422
    assert body["request"]["method"] == "POST"
    assert body["request"]["path"] == "/api/enquiries"
    assert response.headers["X-Request-ID"] == body["request"]["id"]
    assert "private-contact-value" not in response.text
    if "@" in bad_id:
        assert bad_id not in response.text
    else:
        assert body["request"]["id"] == bad_id


def test_openapi_documents_actual_structured_error_contract(tmp_path):
    from app.api.api import create_app
    from infrastructure.persistence.enquiries import SqliteStore

    with TestClient(
        create_app(store=SqliteStore(tmp_path / "schema.sqlite3"), development=True)
    ) as client:
        schema = client.get("/openapi.json").json()
    responses = schema["paths"]["/api/v1/enquiries"]["post"]["responses"]
    for status in (400, 409, 413, 415, 422, 429, 503):
        assert str(status) in responses, "Actual errors must appear in OpenAPI"
        assert responses[str(status)]["content"]["application/json"]["schema"]["$ref"].endswith(
            "/ErrorEnvelope"
        )


def test_unexpected_error_is_sanitized_reference_envelope(tmp_path):
    from fastapi import APIRouter

    from app.api.api import create_app
    from infrastructure.persistence.enquiries import SqliteStore

    router = APIRouter()

    @router.get("/synthetic-error")
    def fail():
        raise RuntimeError("synthetic-private-exception-context")

    with TestClient(
        create_app(
            store=SqliteStore(tmp_path / "unexpected.sqlite3"), additional_routers=(router,)
        ),
        raise_server_exceptions=False,
    ) as client:
        response = client.get("/synthetic-error")
    assert response.status_code == 500
    assert response.headers["content-type"].startswith("application/json"), (
        "Unexpected errors need the safe envelope"
    )
    assert response.json()["error"]["code"] == "internal_error"
    assert "synthetic-private-exception-context" not in response.text


def test_runtime_can_explicitly_select_only_a_development_dotenv(tmp_path):
    from common.config.settings.loader import load_settings

    dotenv = tmp_path / "selected.env"
    dotenv.write_text("SUDEO_SMTP_PORT=2025\n")
    env = {
        "SUDEO_ENV": "development",
        "SUDEO_DEV_DOTENV_PATH": str(dotenv),
        "SUDEO_DATABASE_PATH": str(tmp_path / "selected.sqlite3"),
        "SUDEO_ALLOWED_ORIGINS": "http://localhost:5173",
        "SUDEO_SMTP_HOST": "127.0.0.1",
        "SUDEO_MAIL_FROM": "noreply@example.invalid",
    }
    assert load_settings(environment=env).enquiries.smtp.port == 2025
    with pytest.raises(ValueError, match="dotenv"):
        load_settings(environment={**env, "SUDEO_ENV": "production"})
