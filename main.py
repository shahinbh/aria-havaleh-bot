import os
import secrets
from contextlib import asynccontextmanager

from fastapi import FastAPI, Header, HTTPException, Request
from telegram import Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters

BOT_TOKEN = os.getenv("BOT_TOKEN")
PUBLIC_URL = os.getenv("RENDER_EXTERNAL_URL", "").rstrip("/")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET") or secrets.token_urlsafe(32)

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN environment variable is missing")

if not PUBLIC_URL:
    raise RuntimeError("RENDER_EXTERNAL_URL is missing. Deploy this app as a Render Web Service.")

telegram_app = Application.builder().token(BOT_TOKEN).build()


async def repeat_havaleh(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.effective_message
    if not message or not message.from_user or message.from_user.is_bot:
        return

    original_text = message.text or message.caption
    if not original_text or "حواله" not in original_text:
        return

    await message.reply_text(
        original_text,
        reply_to_message_id=message.message_id,
        allow_sending_without_reply=True,
    )


telegram_app.add_handler(
    MessageHandler(filters.TEXT | filters.CAPTION, repeat_havaleh)
)


@asynccontextmanager
async def lifespan(api: FastAPI):
    await telegram_app.initialize()
    await telegram_app.start()
    await telegram_app.bot.set_webhook(
        url=f"{PUBLIC_URL}/{WEBHOOK_SECRET}",
        secret_token=WEBHOOK_SECRET,
        allowed_updates=Update.ALL_TYPES,
    )
    yield
    await telegram_app.stop()
    await telegram_app.shutdown()


api = FastAPI(lifespan=lifespan)


@api.get("/")
async def health():
    return {"status": "ok", "service": "Aria Havaleh Bot"}


@api.post("/{secret}")
async def telegram_webhook(
    secret: str,
    request: Request,
    x_telegram_bot_api_secret_token: str | None = Header(default=None),
):
    if secret != WEBHOOK_SECRET or x_telegram_bot_api_secret_token != WEBHOOK_SECRET:
        raise HTTPException(status_code=403, detail="Forbidden")

    data = await request.json()
    update = Update.de_json(data, telegram_app.bot)
    await telegram_app.update_queue.put(update)
    return {"ok": True}
