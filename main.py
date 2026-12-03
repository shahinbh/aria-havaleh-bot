import os
import logging
from datetime import datetime
from zoneinfo import ZoneInfo

from telegram import Update
from telegram.constants import ChatType
from telegram.ext import Application, MessageHandler, ContextTypes, filters

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("aria-havaleh")

BOT_TOKEN = os.environ.get("BOT_TOKEN")
TIMEZONE = os.environ.get("TIMEZONE", "Asia/Tehran")

def full_name(user):
    name = " ".join(x for x in [user.first_name, user.last_name] if x)
    return name or user.username or str(user.id)

async def capture_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.effective_message
    chat = update.effective_chat
    user = update.effective_user

    if not message or not chat or not user:
        return
    if chat.type not in (ChatType.GROUP, ChatType.SUPERGROUP):
        return
    if user.is_bot:
        return

    # Capture text and captions. Ignore stickers/media without a caption.
    original_text = message.text or message.caption
    if not original_text or not original_text.strip():
        return

    try:
        local_time = message.date.astimezone(ZoneInfo(TIMEZONE))
        time_text = local_time.strftime("%Y/%m/%d - %H:%M:%S")
    except Exception:
        time_text = message.date.strftime("%Y-%m-%d %H:%M:%S UTC")

    sender = full_name(user)
    record = (
        "🧾 ثبت پیام گروه\n\n"
        f"👤 فرستنده: {sender}\n"
        f"🆔 شناسه تلگرام: {user.id}\n"
        f"🕒 زمان ثبت: {time_text}\n\n"
        "📝 متن اعلام‌شده:\n"
        f"{original_text}\n\n"
        "این متن توسط ربات آریا حواله ثبت و در گروه پاسخ داده شده است."
    )

    try:
        await message.reply_text(
            record,
            allow_sending_without_reply=True,
            disable_web_page_preview=True,
        )
    except Exception:
        logger.exception("Could not reply to message in chat %s", chat.id)

async def post_init(application: Application):
    me = await application.bot.get_me()
    logger.info("Started as @%s", me.username)

def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN environment variable is missing")

    app = Application.builder().token(BOT_TOKEN).post_init(post_init).build()
    app.add_handler(MessageHandler(filters.ALL & ~filters.StatusUpdate.ALL, capture_message))
    logger.info("Starting polling")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
