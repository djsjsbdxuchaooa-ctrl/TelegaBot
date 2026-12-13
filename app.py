import os
import logging
from aiohttp import web
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import Command
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application

BOT_TOKEN = "9203946453:AAGYXhgBOHFCfaeBa5LbgVXYHdTialn6DhI"
# Сюда вставь ссылку на свою страницу (GitHub Pages)
WEBAPP_URL = "https://ТВОЙ_НИК.github.io/giftbot/" 

WEBHOOK_PATH = "/webhook"
WEBHOOK_SECRET = "my_super_secret_word"
BASE_URL = os.environ.get("RENDER_EXTERNAL_URL", "").rstrip("/")

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
dp = Dispatcher()

def gift_kb():
    return InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="🎁 Забрать", web_app=WebAppInfo(url=WEBAPP_URL))
    ]])

@dp.message(Command("start"))
async def cmd_start(msg: Message):
    await msg.answer("Тебе подарок. Жми кнопку.", reply_markup=gift_kb())

@dp.message(Command("id"))
async def cmd_id(msg: Message):
    await msg.answer(f"Твой id: <code>{msg.from_user.id}</code>")

async def on_startup(app: web.Application):
    if BASE_URL:
        webhook_url = f"{BASE_URL}{WEBHOOK_PATH}"
        await bot.set_webhook(url=webhook_url, secret_token=WEBHOOK_SECRET)
        logging.info(f"Webhook установлен: {webhook_url}")
    else:
        logging.warning("RENDER_EXTERNAL_URL не найден. Убедись, что деплой на Render.")

async def health(request):
    return web.Response(text="OK")

def main():
    app = web.Application()
    app.router.add_get("/", health)
    app.router.add_get("/health", health)

    webhook_requests_handler = SimpleRequestHandler(
        dispatcher=dp, bot=bot, secret_token=WEBHOOK_SECRET,
    )
    webhook_requests_handler.register(app, path=WEBHOOK_PATH)
    setup_application(app, dp, bot=bot)
    app.on_startup.append(on_startup)
    
    port = int(os.environ.get("PORT", 8080))
    web.run_app(app, host="0.0.0.0", port=port)

if __name__ == "__main__":
    main()
