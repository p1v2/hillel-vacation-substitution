from flask import Flask, jsonify
from psycopg2 import connect
from psycopg2.extras import RealDictCursor
from flask_cors import CORS
from flask import request
import logging
from telegram import reply, send_message


app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

@app.route("/")
def hello_world():
    return "Hello, World from Docker container !!"

@app.route("/users", methods=["GET", "POST"])
def users_api():
    conn = connect(
        host="db",
        database="postgres",
        user="postgres",
    )
    
    if request.method == "GET":
        try:
            cursor = conn.cursor(cursor_factory=RealDictCursor)
            cursor.execute("SELECT id, name FROM users")
            persons = cursor.fetchall()
            return jsonify(persons)
        finally:
            conn.close()
    else:
        return jsonify({"message": "Method not allowed"})


@app.route("/telegram", methods=["POST"])
def telegram():
    telegram_message = request.json["message"]
    chat_id = telegram_message["chat"]["id"]
    message = telegram_message["text"]
    name = telegram_message["from"]["first_name"]
    logging.warning(f"Telegram message received: {telegram_message}")
    logging.warning(f"Chat ID: {chat_id}")
    logging.warning(f"Message: {message}")
    logging.warning(f"Name: {name}")

    conn = connect(
        host="db",
        database="postgres",
        user="postgres",
    )
    cursor = conn.cursor(cursor_factory=RealDictCursor)

    cursor.execute("SELECT * FROM users WHERE telegram_user_id = %s", (chat_id,))
    user = cursor.fetchone()
    if user:
        reply.delay(chat_id, message)
    else:
        cursor.execute("INSERT INTO users (name, telegram_user_id) VALUES (%s, %s)", (name, chat_id))
        conn.commit()
        conn.close()

        send_message.delay(chat_id, f"Welcome to the app! {name}")

        

    return jsonify({"message": "Telegram message received"})

if __name__ == "__main__":
    app.run(debug=True, port=5001, host="0.0.0.0")
