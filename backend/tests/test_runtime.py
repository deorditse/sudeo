import importlib

import pytest
from fastapi.testclient import TestClient


def settings_type():
    try:
        return importlib.import_module("common.config.settings.models").Settings
    except ModuleNotFoundError:
        pytest.fail("Secret-safe runtime configuration is not implemented")


def environment(tmp_path, port=1025):
    return {
        "SUDEO_ENV": "development",
        "SUDEO_DATABASE_PATH": str(tmp_path / "data.sqlite3"),
        "SUDEO_SMTP_HOST": "127.0.0.1",
        "SUDEO_SMTP_PORT": str(port),
        "SUDEO_MAIL_FROM": "noreply@example.invalid",
        "SUDEO_SMTP_MODE": "plain",
        "SUDEO_ALLOW_INSECURE_LOOPBACK": "true",
        "SUDEO_ALLOWED_ORIGINS": "http://localhost:5173",
    }


def test_explicit_stand_docs_runtime_flag_preserves_production_validation(tmp_path, monkeypatch):
    env = environment(tmp_path)
    env.update(
        {
            "SUDEO_ENV": "production",
            "SUDEO_SMTP_HOST": "smtp.example.invalid",
            "SUDEO_SMTP_MODE": "starttls",
            "SUDEO_ALLOW_INSECURE_LOOPBACK": "false",
            "SUDEO_ALLOWED_ORIGINS": "https://sudeo.ru",
            "SUDEO_STAND_DOCS": "true",
        }
    )
    settings = settings_type().from_mapping(env)
    assert settings.stand_docs is True
    assert settings.development is False
    for key, value in env.items():
        monkeypatch.setenv(key, value)
    factory = importlib.import_module("app.api.api").create_app
    with TestClient(factory()) as client:
        assert client.get("/api/docs/").status_code == 200
        assert client.get("/api/openapi.json").json()["info"]["title"] == "SUDEO API"
        assert client.get("/docs").status_code == 404
    env["SUDEO_STAND_DOCS"] = "false"
    assert settings_type().from_mapping(env).stand_docs is False
    env.pop("SUDEO_STAND_DOCS")
    assert settings_type().from_mapping(env).stand_docs is False
    env["SUDEO_STAND_DOCS"] = "yes"
    with pytest.raises(ValueError):
        settings_type().from_mapping(env)
    env["SUDEO_STAND_DOCS"] = "true"
    env["SUDEO_SMTP_MODE"] = "plain"
    with pytest.raises(ValueError):
        settings_type().from_mapping(env)


def test_configuration_has_no_secret_values_in_repr_or_validation_errors(tmp_path):
    env = environment(tmp_path)
    env["SUDEO_SMTP_USER"] = "test-user"
    env["SUDEO_SMTP_PASSWORD"] = "test-only-private-context"
    settings = settings_type().from_mapping(env)
    assert "test-only-private-context" not in repr(settings)
    env["SUDEO_SMTP_PORT"] = "invalid"
    with pytest.raises(ValueError) as error:
        settings_type().from_mapping(env)
    assert "test-only-private-context" not in str(error.value)


@pytest.mark.parametrize(
    "changes",
    [
        {"SUDEO_ENV": "production"},
        {"SUDEO_DATABASE_PATH": "relative.sqlite3"},
        {"SUDEO_SMTP_HOST": ""},
        {"SUDEO_ALLOWED_ORIGINS": "https://bad.example.invalid/path"},
        {"SUDEO_ALLOWED_ORIGINS": "*"},
    ],
)
def test_invalid_runtime_configuration_fails_closed(tmp_path, changes):
    env = environment(tmp_path)
    env.update(changes)
    with pytest.raises(ValueError):
        settings_type().from_mapping(env)


def test_runtime_factory_runs_http_to_persistent_queue_to_real_smtp(
    tmp_path, payload, smtp_sink, monkeypatch
):
    port, messages = smtp_sink
    for key, value in environment(tmp_path, port).items():
        monkeypatch.setenv(key, value)
    module = importlib.import_module("app.api.api")
    factory = getattr(module, "create_app", None)
    assert callable(factory), "Configured application factory is not implemented"
    app = factory()
    with TestClient(app) as client:
        assert client.get("/health/ready").status_code == 200
        response = client.post(
            "/api/enquiries",
            json=payload,
            headers={"Idempotency-Key": "fixture-key-0001", "Origin": "http://localhost:5173"},
        )
        assert response.status_code == 201
        assert response.headers["access-control-allow-origin"] == "http://localhost:5173"
        sender, recipients, raw = messages.get(timeout=5)
        assert recipients == ["info@sudeo.ru"]
        assert response.json()["id"].encode() in raw
    assert app.state.store.delivery_state(response.json()["id"])["state"] == "sent"
