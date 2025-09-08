import sqlite3
from message import Message

def create_table():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY AUTOINCREMENT, text TEXT, from_user TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
    conn.commit()
    conn.close()

def add_message(message: Message):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO messages (text, from_user) VALUES (?, ?)", (message.text, message.from_user))
    conn.commit()
    conn.close()

def get_messages():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT text, from_user FROM messages ORDER BY created_at ASC")
    messages = cursor.fetchall()
    conn.close()
    
    return [Message(text=message[0], from_user=message[1]) for message in messages]
