from fastapi import FastAPI, WebSocket
from fastapi.responses import FileResponse
from message import Message
from db import create_table
from bots import bots
import asyncio

app = FastAPI()


def reply_to_message(message: Message):
    return Message(text="You said: " + message.text, from_user="bot")

active_connections: list[WebSocket] = []


async def broadcast(message: Message):
    for connection in active_connections:
        try:
            await connection.send_text(message.model_dump_json())
        except Exception as e:
            print(f"Error sending message to {connection}: {e}")
            active_connections.remove(connection)


@app.websocket("/ws")
async def chat(websocket: WebSocket):
    await websocket.accept()
    active_connections.append(websocket)

    while True:
        for bot in bots:
            bot_message = bot.reply()
            await broadcast(bot_message)
            await asyncio.sleep(1)


@app.get("/")
def index():
    return FileResponse("index.html")


@app.on_event("startup")
def startup():
    create_table()