import importlib

import pytest


def components():
    try:
        return (
            importlib.import_module("sudeo_backend.modules.enquiries.application.submit"),
            importlib.import_module("sudeo_backend.modules.enquiries.infrastructure.sqlite"),
        )
    except ModuleNotFoundError:
        pytest.fail("Durable enquiry submission is not implemented")


def test_accepted_enquiry_survives_restart_and_retry_without_duplicate_job(tmp_path, payload):
    app, infra = components()
    path = tmp_path / "enquiries.sqlite3"
    store = infra.SqliteStore(path)
    submit = app.SubmitEnquiry(store, clock=lambda: 1000.0)
    first = submit.execute(payload, "fixture-key-0001", "127.0.0.1")
    restarted = infra.SqliteStore(path)
    again = app.SubmitEnquiry(restarted, clock=lambda: 1001.0).execute(
        payload, "fixture-key-0001", "127.0.0.1"
    )
    assert first == again
    assert first.id
    assert restarted.counts() == {"enquiries": 1, "outbox": 1}


def test_same_key_with_changed_payload_is_a_conflict(tmp_path, payload):
    app, infra = components()
    store = infra.SqliteStore(tmp_path / "data.sqlite3")
    submit = app.SubmitEnquiry(store)
    submit.execute(payload, "fixture-key-0001", "127.0.0.1")
    with pytest.raises(ValueError, match="Idempotency conflict"):
        submit.execute({**payload, "name": "Different QA"}, "fixture-key-0001", "127.0.0.1")
    assert store.counts() == {"enquiries": 1, "outbox": 1}


@pytest.mark.parametrize("key", ["", "x", "key with spaces", "x" * 129, "line\r\nheader"])
def test_invalid_idempotency_key_never_reaches_persistence(tmp_path, payload, key):
    app, infra = components()
    store = infra.SqliteStore(tmp_path / "data.sqlite3")
    with pytest.raises(ValueError, match="Invalid idempotency key"):
        app.SubmitEnquiry(store).execute(payload, key, "127.0.0.1")
    assert store.counts() == {"enquiries": 0, "outbox": 0}


def test_rate_limit_blocks_new_jobs_but_not_retries_and_expires(tmp_path, payload):
    app, infra = components()
    now = [1000.0]
    store = infra.SqliteStore(tmp_path / "data.sqlite3")
    submit = app.SubmitEnquiry(store, clock=lambda: now[0])
    first = submit.execute(payload, "fixture-key-0000", "127.0.0.1")
    for n in range(1, 5):
        submit.execute(payload, f"fixture-key-{n:04}", "127.0.0.1")
    assert submit.execute(payload, "fixture-key-0000", "127.0.0.1") == first
    with pytest.raises(Exception, match="Rate limit"):
        submit.execute(payload, "fixture-key-0005", "127.0.0.1")
    now[0] += 61
    submit.execute(payload, "fixture-key-0006", "127.0.0.1")
    assert store.counts() == {"enquiries": 6, "outbox": 6}


def test_backlog_capacity_fails_closed_without_creating_a_partial_receipt(tmp_path, payload):
    app, infra = components()
    store = infra.SqliteStore(tmp_path / "data.sqlite3", capacity=2)
    submit = app.SubmitEnquiry(store)
    for n in range(2):
        submit.execute(payload, f"fixture-key-{n:04}", "127.0.0.1")
    with pytest.raises(ValueError, match="Outbox capacity"):
        submit.execute(payload, "fixture-key-0002", "127.0.0.1")
    assert store.counts() == {"enquiries": 2, "outbox": 2}


def test_concurrent_retries_create_one_enquiry_and_one_job(tmp_path, payload):
    from concurrent.futures import ThreadPoolExecutor

    app, infra = components()
    store = infra.SqliteStore(tmp_path / "data.sqlite3")
    submit = app.SubmitEnquiry(store)
    with ThreadPoolExecutor(max_workers=8) as pool:
        receipts = list(
            pool.map(lambda _: submit.execute(payload, "fixture-key-0001", "127.0.0.1"), range(16))
        )
    assert len({receipt.id for receipt in receipts}) == 1
    assert store.counts() == {"enquiries": 1, "outbox": 1}


def test_existing_unprotected_database_is_rejected(tmp_path):
    _, infra = components()
    path = tmp_path / "data.sqlite3"
    path.touch(mode=0o644)
    path.chmod(0o644)
    with pytest.raises(ValueError, match="permissions"):
        infra.SqliteStore(path)
