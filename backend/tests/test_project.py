import importlib

import pytest
from fastapi import APIRouter
from fastapi.testclient import TestClient


def project():
    try:
        return importlib.import_module("sudeo_backend.main")
    except ModuleNotFoundError:
        pytest.fail("General modular FastAPI project is not implemented")


def test_new_router_can_be_connected_without_changing_enquiry_business_logic(tmp_path):
    module = project()
    from sudeo_backend.modules.enquiries.infrastructure.sqlite import SqliteStore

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
    from sudeo_backend.modules.enquiries.infrastructure.sqlite import SqliteStore

    with TestClient(module.create_app(store=SqliteStore(tmp_path / "data.sqlite3"))) as client:
        assert client.get("/docs").status_code == 404
        assert client.get("/openapi.json").status_code == 404
