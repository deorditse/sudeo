import importlib

import pytest
from fastapi.testclient import TestClient


def load_app(store, **kwargs):
    try:
        module = importlib.import_module("sudeo_backend.main")
    except ModuleNotFoundError:
        pytest.fail("Enquiry HTTP application is not implemented")
    return module.create_app(store=store, **kwargs)


def test_http_submission_returns_durable_receipt_from_real_sqlite(tmp_path, payload):
    from sudeo_backend.modules.enquiries.infrastructure.sqlite import SqliteStore

    store = SqliteStore(tmp_path / "data.sqlite3")
    with TestClient(load_app(store)) as client:
        response = client.post(
            "/api/enquiries", json=payload, headers={"Idempotency-Key": "fixture-key-0001"}
        )
    assert response.status_code == 201
    assert response.json()["status"] == "accepted"
    assert response.json()["durable"] is True
    assert response.json()["id"]
    assert store.counts() == {"enquiries": 1, "outbox": 1}


@pytest.mark.parametrize(
    "kind,status",
    [
        ("invalid", 422),
        ("missing-key", 400),
        ("malformed", 400),
        ("content-type", 415),
        ("oversized", 413),
        ("origin", 403),
    ],
)
def test_bad_http_input_never_persists_or_leaks_values(tmp_path, payload, kind, status):
    import json

    from sudeo_backend.modules.enquiries.infrastructure.sqlite import SqliteStore

    store = SqliteStore(tmp_path / "data.sqlite3")
    headers = {"Idempotency-Key": "fixture-key-0001", "Content-Type": "application/json"}
    body = json.dumps(payload)
    if kind == "invalid":
        body = json.dumps({**payload, "contact": "invalid-contact-value"})
    elif kind == "missing-key":
        headers.pop("Idempotency-Key")
    elif kind == "malformed":
        body = "{invalid"
    elif kind == "content-type":
        headers["Content-Type"] = "text/plain"
    elif kind == "oversized":
        body = " " * 40000
    elif kind == "origin":
        headers["Origin"] = "https://unapproved.example.invalid"
    with TestClient(load_app(store), raise_server_exceptions=False) as client:
        response = client.post("/api/enquiries", content=body, headers=headers)
    assert response.status_code == status
    assert "invalid-contact-value" not in response.text
    assert store.counts() == {"enquiries": 0, "outbox": 0}


def test_http_retry_conflict_and_rate_statuses(tmp_path, payload):
    from sudeo_backend.modules.enquiries.infrastructure.sqlite import SqliteStore

    with TestClient(
        load_app(SqliteStore(tmp_path / "data.sqlite3")), raise_server_exceptions=False
    ) as client:
        headers = {"Idempotency-Key": "fixture-key-0000"}
        first = client.post("/api/enquiries", json=payload, headers=headers)
        retry = client.post("/api/enquiries", json=payload, headers=headers)
        assert retry.json() == first.json()
        conflict = client.post(
            "/api/enquiries", json={**payload, "name": "Different QA"}, headers=headers
        )
        assert conflict.status_code == 409
        for n in range(1, 5):
            assert (
                client.post(
                    "/api/enquiries",
                    json=payload,
                    headers={"Idempotency-Key": f"fixture-key-{n:04}"},
                ).status_code
                == 201
            )
        limited = client.post(
            "/api/enquiries", json=payload, headers={"Idempotency-Key": "fixture-key-0005"}
        )
        assert limited.status_code == 429
        assert limited.headers["Retry-After"] == "60"


def test_unavailable_database_is_503_and_never_a_durable_receipt(tmp_path, payload):
    from sudeo_backend.modules.enquiries.infrastructure.sqlite import SqliteStore

    store = SqliteStore(tmp_path / "data.sqlite3")
    with store.connection() as db:
        db.execute("DROP TABLE enquiries")
    with TestClient(load_app(store), raise_server_exceptions=False) as client:
        response = client.post(
            "/api/enquiries", json=payload, headers={"Idempotency-Key": "fixture-key-0001"}
        )
        assert response.status_code == 503
        assert "id" not in response.json()
        assert client.get("/health/ready").status_code == 503
