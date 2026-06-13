from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
)
import threading
import queue

# =====================
# GLOBALS
# =====================
runner_instance = None
runner_thread = None
CHAT_ID = None
message_queue = queue.Queue()


# =====================
# NOTIFIER (THREAD SAFE)
# =====================
def notify(text: str):
    """
    Runner thread içinden sadece kuyruğa atar
    """
    if CHAT_ID:
        message_queue.put(text)


# =====================
# QUEUE CONSUMER (ASYNC)
# =====================
async def flush_queue(context: ContextTypes.DEFAULT_TYPE):
    """
    Telegram event loop içinde çalışır
    """
    while not message_queue.empty():
        text = message_queue.get()
        await context.bot.send_message(chat_id=CHAT_ID, text=text)


# =====================
# TELEGRAM COMMANDS
# =====================
async def start_bot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global CHAT_ID, runner_thread

    CHAT_ID = update.effective_chat.id

    if runner_thread and runner_thread.is_alive():
        await update.message.reply_text("⚠️ Bot zaten çalışıyor")
        return

    def run_runner():
        runner_instance.start()

    runner_thread = threading.Thread(
        target=run_runner,
        daemon=True
    )
    runner_thread.start()

    await update.message.reply_text("🚀 Trade bot başlatıldı")


async def stop_bot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if runner_instance:
        runner_instance.running = False
        await update.message.reply_text("⛔ Trade bot durduruldu")


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not runner_instance:
        await update.message.reply_text("Bot çalışmıyor")
        return

    await update.message.reply_text(
        f"""
📊 DURUM
Pozisyon: {runner_instance.position}
Entry: {runner_instance.entry_price}
Balance: {runner_instance.balance}
"""
    )


# =====================
# BOT STARTER
# =====================
def start_telegram_bot(token, runner):
    global runner_instance

    runner_instance = runner
    runner_instance.notifier = notify

    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start_bot))
    app.add_handler(CommandHandler("stop", stop_bot))
    app.add_handler(CommandHandler("status", status))

    # 🔥 THREAD → ASYNC KÖPRÜSÜ
    app.job_queue.run_repeating(flush_queue, interval=1)

    print("🤖 Telegram bot çalışıyor...")
    app.run_polling()
