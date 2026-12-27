import importlib

import pytest
from fastapi import APIRouter
from fastapi.testclient import TestClient


def project():
    try:
        return importlib.import_module("app.api.api")
    except ModuleNotFoundError:
        pytest.fail("General modular FastAPI project is not implemented")


def test_new_router_can_be_connected_without_changing_enquiry_business_logic(tmp_path):
    module = project()
    from infrastructure.persistence.enquiries import SqliteStore

    router = APIRouter(prefix="/api/v1/example", tags=["example"])

    @router.get("/ping")
    def ping():
        return {"feature": "connected"}

    app = module.create_app(
        store=SqliteStore(tmp_path / "data.sqlite3"), additional_routers=(router,), development=True
    )
    with TestClient(app) as client:
        assert client.get("/api/v1/example/ping").json() == {"feature": "connected"}
        assert client.get("/health/live").status_code == 200
        assert client.get("/docs").status_code == 200
        schema = client.get("/openapi.json").json()
    assert "/api/v1/enquiries" in schema["paths"]
    operation = schema["paths"]["/api/v1/enquiries"]["post"]
    assert "requestBody" in operation
    assert "201" in operation["responses"]
    assert any(
        p["name"] == "Idempotency-Key" and p["required"] for p in operation.get("parameters", [])
    )
    assert "/api/enquiries" not in schema["paths"], (
        "compatibility route must not duplicate the public API docs"
    )


def test_production_docs_are_not_exposed_implicitly(tmp_path):
    module = project()
    from infrastructure.persistence.enquiries import SqliteStore

    with TestClient(module.create_app(store=SqliteStore(tmp_path / "data.sqlite3"))) as client:
        assert client.get("/docs").status_code == 404
        assert client.get("/openapi.json").status_code == 404
        assert client.get("/api/docs/").status_code == 404
        assert client.get("/api/openapi.json").status_code == 404


def test_explicit_stand_docs_use_project_origin_without_development(tmp_path):
    from infrastructure.persistence.enquiries import SqliteStore

    app = project().create_app(store=SqliteStore(tmp_path / "data.sqlite3"), stand_docs=True)
    with TestClient(app) as client:
        response = client.get("/api/docs/")
        assert response.status_code == 200
        assert "/api/openapi.json" in response.text
        assert client.get("/docs/oauth2-redirect").status_code == 404
        schema = client.get("/api/openapi.json").json()
        assert "/api/v1/enquiries" in schema["paths"]
        assert "/api/api/v1/enquiries" not in schema["paths"]
        assert client.get("/docs").status_code == 404
        assert client.get("/openapi.json").status_code == 404
