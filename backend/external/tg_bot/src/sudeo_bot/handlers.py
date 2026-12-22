from aiogram import Dispatcher, Router
from aiogram.filters import CommandStart
from aiogram.types import Message


def create_dispatcher() -> Dispatcher:
    router = Router(name="greeting")

    @router.message(CommandStart())
    async def greet(message: Message) -> None:
        await message.answer("Привет всем")

    dispatcher = Dispatcher()
    dispatcher.include_router(router)
    return dispatcher
