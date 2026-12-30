import os
import threading
from flask import Flask
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import yt_dlp

TOKEN = os.environ.get("TOKEN")
app_web = Flask(__name__)

@app_web.route('/')
def home():
    return "Bot кор мекунад!"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Салом! Линки TikTok / Instagram / YouTube-ро фирист, ман видеоро мегирам 🎥")

async def download(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()
    await update.message.reply_text("⏳ Дар ҳоли зеркашӣ...")
    try:
        ydl_opts = {'format': 'best', 'outtmpl': 'video.%(ext)s', 'quiet': True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
        with open(filename, 'rb') as f:
            await update.message.reply_video(video=f, caption="Тайёр! ✅ @PrimeLink")
        os.remove(filename)
    except Exception as e:
        await update.message.reply_text(f"Хатогӣ: {e}")

def run_bot():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download))
    print("Bot кор мекунад...")
    app.run_polling()

threading.Thread(target=run_bot).start()

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app_web.run(host='0.0.0.0', port=port)