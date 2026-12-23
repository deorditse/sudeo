import queue
import socket

import pytest
from aiosmtpd.controller import Controller


@pytest.fixture
def payload():
    return {
        "name": "Synthetic QA",
        "contact": "qa@example.invalid",
        "service": "crm",
        "task": "Synthetic enquiry used only by local automated tests.",
        "page": "/contacts",
        "submittedAt": "2026-12-20T00:00:00Z",
        "utm": {"source": None, "medium": None, "campaign": None},
    }


@pytest.fixture
def smtp_sink():
    messages = queue.Queue()

    class Sink:
        async def handle_DATA(self, server, session, envelope):
            messages.put((envelope.mail_from, envelope.rcpt_tos, envelope.content))
            return "250 Accepted by local test sink"

    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    controller = Controller(Sink(), hostname="127.0.0.1", port=port)
    controller.start()
    try:
        yield port, messages
    finally:
        controller.stop()
