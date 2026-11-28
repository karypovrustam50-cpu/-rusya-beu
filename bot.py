import os
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = int(os.environ["ADMIN_TELEGRAM_ID"])
API_URL = os.environ["API_URL"].rstrip("/")
ADMIN_SECRET = os.environ["ADMIN_API_SECRET"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("RUSYA BEU код башкаруу боту. Командалар: /key 1, /key 7, /key 30")

async def key(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        await update.message.reply_text("Бул команда администратор үчүн гана.")
        return
    if len(context.args) != 1 or context.args[0] not in ("1", "7", "30"):
        await update.message.reply_text("Колдонуу: /key 1 же /key 7 же /key 30")
        return
    response = requests.post(
        f"{API_URL}/admin/create-key",
        json={"days": int(context.args[0])},
        headers={"X-Admin-Secret": ADMIN_SECRET},
        timeout=15,
    )
    if response.ok:
        data = response.json()
        await update.message.reply_text(f"Жаңы код: {data['code']}\nМөөнөтү: {data['days']} күн")
    else:
        await update.message.reply_text("Код түзүлгөн жок. Сервердин жөндөөлөрүн текшериңиз.")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("key", key))
    app.run_polling()

if __name__ == "__main__":
    main()
