import importlib
from email import policy
from email.parser import BytesParser

import pytest

from sudeo_backend.modules.enquiries.application.submit import SubmitEnquiry
from sudeo_backend.modules.enquiries.infrastructure.sqlite import SqliteStore


def mailer_type():
    try:
        return importlib.import_module(
            "sudeo_backend.modules.enquiries.infrastructure.smtp"
        ).SmtpMailer
    except ModuleNotFoundError:
        pytest.fail("SMTP adapter is not implemented")


def test_durable_enquiry_reaches_real_local_smtp_with_fixed_recipient(tmp_path, payload, smtp_sink):
    from sudeo_backend.modules.enquiries.application.deliver import DeliverNext

    port, messages = smtp_sink
    store = SqliteStore(tmp_path / "data.sqlite3")
    receipt = SubmitEnquiry(store, clock=lambda: 1000).execute(
        payload, "fixture-key-0001", "127.0.0.1"
    )
    mailer = mailer_type()(
        host="127.0.0.1",
        port=port,
        sender="noreply@example.invalid",
        mode="plain",
        allow_insecure_loopback=True,
    )
    assert DeliverNext(store, mailer, clock=lambda: 1000).execute() is True
    sender, recipients, raw = messages.get(timeout=2)
    message = BytesParser(policy=policy.default).parsebytes(raw)
    assert sender == "noreply@example.invalid"
    assert recipients == ["info@sudeo.ru"]
    assert message["To"] == "info@sudeo.ru"
    assert message["Date"] is not None
    assert message["Reply-To"] == "qa@example.invalid"
    assert receipt.id in message["Message-ID"]
    assert payload["task"] in message.get_body(preferencelist=("plain",)).get_content()
    assert store.delivery_state(receipt.id)["state"] == "sent"


@pytest.mark.parametrize(
    "options",
    [
        {"host": "smtp.example.invalid", "mode": "plain", "allow_insecure_loopback": True},
        {"host": "127.0.0.1", "mode": "plain"},
        {"mode": "unsupported"},
        {"port": 0},
        {"sender": "bad\r\nBcc: other@example.invalid"},
    ],
)
def test_invalid_or_insecure_smtp_configuration_fails_before_network(options):
    settings = {"host": "smtp.example.invalid", "port": 587, "sender": "noreply@example.invalid"}
    settings.update(options)
    with pytest.raises(ValueError):
        mailer_type()(**settings)


@pytest.mark.parametrize("mode", ["starttls", "ssl"])
def test_production_transports_use_verified_tls_and_phone_is_not_a_reply_header(
    monkeypatch, payload, mode
):
    import ssl

    from sudeo_backend.modules.enquiries.domain.enquiry import Enquiry

    module = importlib.import_module("sudeo_backend.modules.enquiries.infrastructure.smtp")
    observed = {}

    def verified(context):
        assert context.verify_mode == ssl.CERT_REQUIRED
        assert context.check_hostname is True
        observed["verified"] = True

    class Transport:
        def __init__(self, *args, **kwargs):
            if "context" in kwargs:
                verified(kwargs["context"])

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def starttls(self, *, context):
            verified(context)

        def send_message(self, message, **kwargs):
            assert observed.get("verified") is True
            assert "Reply-To" not in message
            assert kwargs["to_addrs"] == ["info@sudeo.ru"]
            observed["sent"] = True
            return {}

    monkeypatch.setattr(module.smtplib, "SMTP", Transport)
    monkeypatch.setattr(module.smtplib, "SMTP_SSL", Transport)
    enquiry = Enquiry.from_mapping({**payload, "contact": "+79991234567"})
    module.SmtpMailer(
        host="smtp.example.invalid", port=587, sender="noreply@example.invalid", mode=mode
    ).send(enquiry, "fixture-id")
    assert observed == {"verified": True, "sent": True}
