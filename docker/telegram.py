from dotenv import load_dotenv
import os
import requests
from job_server import app
import logging
from magic import reply as magic_reply
load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


@app.task(max_retries=3, autoretry_for=(Exception,))
def send_message(chat_id, message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message
    }
    requests.post(url, json=payload)
    logging.info(f"Message sent to {chat_id}: {message}")


@app.task(max_retries=3, autoretry_for=(Exception,))
def reply(chat_id, message):
    reply = magic_reply(message)
    send_message.delay(chat_id, reply)
    logging.info(f"Message sent to {chat_id}: {reply}")
