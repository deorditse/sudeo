"""Standalone polling entrypoint; credentials and updates are never printed."""

import asyncio
import logging
import os
import sys
from pathlib import Path

from aiogram import Bot
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.client.telegram import TelegramAPIServer

from sudeo_bot.config import ConfigurationError, Settings
from sudeo_bot.handlers import create_dispatcher


async def run(settings: Settings, ready: Path) -> None:
    session = AiohttpSession(api=TelegramAPIServer.from_base(settings.api_origin))
    bot = Bot(settings.token, session=session)
    dispatcher = create_dispatcher()
    ready.unlink(missing_ok=True)
    try:
        await bot.get_me()
        ready.write_text("ready\n")
        await dispatcher.start_polling(
            bot,
            allowed_updates=["message"],
            polling_timeout=10,
            handle_as_tasks=False,
        )
    finally:
        ready.unlink(missing_ok=True)
        await session.close()
        await dispatcher.storage.close()


def main() -> int:
    # Framework exception logs may include Bot API URLs or user-controlled content.
    logging.disable(logging.CRITICAL)
    try:
        settings = Settings.load(os.environ)
        ready = Path(os.environ.get("SUDEO_BOT_READY_PATH", "/tmp/sudeo-bot-ready"))
        asyncio.run(run(settings, ready))
    except ConfigurationError:
        print("Invalid bot configuration", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        return 0
    except Exception:
        print("Bot stopped: runtime failure", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
