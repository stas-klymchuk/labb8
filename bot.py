import asyncio
import os
from pathlib import Path

from aiogram import Bot, Dispatcher, types
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env", override=True)
dp = Dispatcher()


@dp.message()
async def echo(message: types.Message) -> None:
    if message.text:
        await message.answer(message.text)


async def main() -> None:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise ValueError("Не знайдено BOT_TOKEN у файлі .env")

    bot = Bot(token=token)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())