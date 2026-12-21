import importlib

import pytest

from sudeo_backend.modules.enquiries.application.submit import SubmitEnquiry
from sudeo_backend.modules.enquiries.infrastructure.sqlite import SqliteStore


def delivery_type():
    try:
        return importlib.import_module(
            "sudeo_backend.modules.enquiries.application.deliver"
        ).DeliverNext
    except ModuleNotFoundError:
        pytest.fail("Outbox delivery use-case is not implemented")


class Collector:
    def __init__(self):
        self.messages = []

    def send(self, enquiry, identifier):
        self.messages.append((enquiry, identifier))


def test_worker_delivers_a_persisted_job_once_and_records_success(tmp_path, payload):
    path = tmp_path / "data.sqlite3"
    store = SqliteStore(path)
    accepted = SubmitEnquiry(store, clock=lambda: 1000).execute(
        payload, "fixture-key-0001", "127.0.0.1"
    )
    mail = Collector()
    delivery = delivery_type()(SqliteStore(path), mail, clock=lambda: 1000)
    assert delivery.execute() is True
    assert delivery.execute() is False
    assert len(mail.messages) == 1
    assert mail.messages[0][1] == accepted.id
    assert store.delivery_state(accepted.id)["state"] == "sent"


def test_failed_delivery_is_safely_retried_with_backoff_and_stops(tmp_path, payload):
    class Failing:
        def send(self, enquiry, identifier):
            raise OSError("private-failure-context")

    store = SqliteStore(tmp_path / "data.sqlite3")
    accepted = SubmitEnquiry(store, clock=lambda: 1000).execute(
        payload, "fixture-key-0001", "127.0.0.1"
    )
    now = [1000.0]
    delivery = delivery_type()(store, Failing(), clock=lambda: now[0])
    for attempt in range(1, 6):
        assert delivery.execute() is True
        state = store.delivery_state(accepted.id)
        assert state["attempts"] == attempt
        assert state["error_code"] == "delivery_failed"
        assert "private-failure-context" not in str(state)
        assert delivery.execute() is False
        now[0] += 300
    assert store.delivery_state(accepted.id)["state"] == "dead"


def test_expired_lease_is_reclaimed_and_stale_owner_cannot_finish(tmp_path, payload):
    store = SqliteStore(tmp_path / "data.sqlite3")
    accepted = SubmitEnquiry(store, clock=lambda: 1000).execute(
        payload, "fixture-key-0001", "127.0.0.1"
    )
    old = store.claim(1000)
    assert store.claim(1001) is None
    replacement = SqliteStore(store.path).claim(1061)
    assert replacement.id == old.id
    assert replacement.token != old.token
    assert store.complete(old, True, 1062) is False
    assert store.complete(replacement, True, 1063) is True
    assert store.delivery_state(accepted.id)["state"] == "sent"


def test_repeated_crashes_cannot_exceed_attempt_limit(tmp_path, payload):
    store = SqliteStore(tmp_path / "data.sqlite3")
    accepted = SubmitEnquiry(store, clock=lambda: 1000).execute(
        payload, "fixture-key-0001", "127.0.0.1"
    )
    for attempt in range(5):
        assert store.claim(1000 + attempt * 61) is not None
    assert store.claim(1400) is None
    assert store.delivery_state(accepted.id)["state"] == "dead"
