import os
import requests
from dotenv import load_dotenv

from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

from speech.speech_to_text import transcribe_audio

# Load environment variables
load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# FastAPI endpoint
API_URL = "http://127.0.0.1:8000/chat"


# ---------- TEXT MESSAGE HANDLER ----------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_message = update.message.text

    response = requests.post(
        API_URL,
        json={"message": user_message}
    )

    result = response.json()
    answer = result["answer"]

    await update.message.reply_text(answer)


# ---------- VOICE MESSAGE HANDLER ----------
async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):

    voice = update.message.voice

    # Download voice file
    file = await context.bot.get_file(voice.file_id)

    audio_path = "voice_message.ogg"
    await file.download_to_drive(audio_path)

    # Convert speech → text
    user_message = transcribe_audio(audio_path)

    print("Transcribed voice:", user_message)

    # Send to FastAPI chatbot
    response = requests.post(
        API_URL,
        json={"message": user_message}
    )

    result = response.json()
    answer = result["answer"]

    await update.message.reply_text(answer)


def main():

    app = ApplicationBuilder().token(TOKEN).build()

    # Text handler
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Voice handler
    app.add_handler(MessageHandler(filters.VOICE, handle_voice))

    print("Telegram bot running...")

    app.run_polling()


if __name__ == "__main__":
    main()