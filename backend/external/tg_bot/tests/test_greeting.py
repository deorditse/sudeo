import asyncio
from datetime import datetime, timezone

from aiogram import Bot
from aiogram.client.session.base import BaseSession
from aiogram.methods import SendMessage
from aiogram.types import Chat, Message, Update

TOKEN = "123456789:SYNTHETIC_NOT_A_REAL_TELEGRAM_TOKEN"


class RecordingSession(BaseSession):
    def __init__(self):
        super().__init__()
        self.sent = []

    async def close(self):
        pass

    async def make_request(self, bot, method, timeout=None):
        assert isinstance(method, SendMessage)
        self.sent.append(method)
        return Message(
            message_id=2,
            date=datetime.now(timezone.utc),
            chat=Chat(id=42, type="private"),
            text=method.text,
        )

    async def stream_content(self, url, **kwargs):
        yield b""


def dispatch(text):
    from sudeo_bot.handlers import create_dispatcher

    async def run():
        session = RecordingSession()
        bot = Bot(TOKEN, session=session)
        update = Update.model_validate(
            {
                "update_id": 1,
                "message": {
                    "message_id": 1,
                    "date": 1800000000,
                    "chat": {"id": 42, "type": "private"},
                    "from": {"id": 42, "is_bot": False, "first_name": "Synthetic"},
                    "text": text,
                    "entities": [
                        {"type": "bot_command", "offset": 0, "length": len(text.split()[0])}
                    ]
                    if text.startswith("/")
                    else [],
                },
            }
        )
        dispatcher = create_dispatcher()
        try:
            await dispatcher.feed_update(bot, update)
            return session.sent
        finally:
            await dispatcher.storage.close()
            await bot.session.close()

    return asyncio.run(run())


def test_start_sends_exactly_one_greeting_to_originating_chat():
    sent = dispatch("/start")
    assert [(m.chat_id, m.text) for m in sent] == [(42, "Привет всем")]


def test_unrelated_text_and_unknown_command_are_ignored():
    assert dispatch("hello") == []
    assert dispatch("/unknown") == []
