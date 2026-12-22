"""Synthetic Bot API fixture. Never proxy to Telegram or accept a real token."""

import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

TOKEN = "123456789:SYNTHETIC_NOT_A_REAL_TELEGRAM_TOKEN"
USER = {"id": 123456789, "is_bot": True, "first_name": "Synthetic", "username": "sudeo_fixture_bot"}
USER.update(
    {
        name: False
        for name in (
            "can_join_groups",
            "can_read_all_group_messages",
            "supports_guest_queries",
            "supports_inline_queries",
            "needs_inline_query_location",
            "can_connect_to_business",
            "has_main_web_app",
            "has_topics_enabled",
            "allows_users_to_create_topics",
            "has_topic_sidebar",
            "can_manage_bots",
            "supports_join_request_queries",
        )
    }
)
UPDATE = {
    "update_id": 1,
    "message": {
        "message_id": 1,
        "date": 1800000000,
        "chat": {"id": 42, "type": "private"},
        "from": {"id": 42, "is_bot": False, "first_name": "Synthetic"},
        "text": "/start",
        "entities": [{"type": "bot_command", "offset": 0, "length": 6}],
    },
}


class Fixture(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address):
        super().__init__(address, Handler)
        self.sent = []
        self.delivered = False
        self.methods = []


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, body, status=200):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/__test/state":
            self.reply(
                {"synthetic": True, "sent": self.server.sent, "methods": self.server.methods}
            )
        else:
            self.reply({}, 404)

    def do_POST(self):
        prefix = f"/bot{TOKEN}/"
        if not self.path.startswith(prefix):
            self.reply({"ok": False, "description": "Synthetic credentials only"}, 401)
            return
        method = self.path[len(prefix) :]
        self.server.methods.append(method)
        length = int(self.headers.get("Content-Length", "0"))
        if length > 16384:
            self.reply({}, 413)
            return
        fields = parse_qs(self.rfile.read(length).decode())
        if method == "getMe":
            result = USER
        elif method == "getUpdates":
            if not self.server.delivered:
                self.server.delivered = True
                result = [UPDATE]
            else:
                time.sleep(0.1)
                result = []
        elif method == "sendMessage":
            text = fields.get("text", [""])[0]
            chat = int(fields.get("chat_id", ["0"])[0])
            self.server.sent.append({"chat_id": chat, "text": text})
            result = {
                "message_id": 2,
                "date": 1800000001,
                "chat": {"id": chat, "type": "private"},
                "text": text,
            }
        else:
            self.reply({"ok": False, "description": "Unsupported fixture method"}, 400)
            return
        self.reply({"ok": True, "result": result})


if __name__ == "__main__":
    Fixture(("0.0.0.0", 8081)).serve_forever()
