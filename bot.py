import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import Command
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    WebAppInfo,
)

BOT_TOKEN = "9203946453:AAGYXhgBOHFCfaeBa5LbgVXYHdTialn6DhI"
WEBAPP_URL = "https://example.com"  # заменишь позже
ADMIN_ID = 0

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
dp = Dispatcher()


def gift_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="🎁 Забрать подарок", web_app=WebAppInfo(url=WEBAPP_URL))
    ]])


@dp.message(Command("start"))
async def cmd_start(msg: Message) -> None:
    await msg.answer("Тебе подарок. Жми кнопку.", reply_markup=gift_kb())


@dp.message(Command("id"))
async def cmd_id(msg: Message) -> None:
    await msg.answer(f"Твой id: <code>{msg.from_user.id}</code>")


async def main() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
