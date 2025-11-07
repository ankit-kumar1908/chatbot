import sqlite3
import os

DB_PATH = "mindmend.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT,
        user_message TEXT,
        bot_response TEXT,
        sentiment TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )''')

    cur.execute('''CREATE TABLE IF NOT EXISTS mood_checkin (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT,
        mood TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )''')
    conn.commit()
    conn.close()

def log_conversation(session_id, user_msg, bot_msg, sentiment):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("INSERT INTO logs (session_id, user_message, bot_response, sentiment) VALUES (?, ?, ?, ?)",
                (session_id, user_msg, bot_msg, sentiment))
    conn.commit()
    conn.close()

def log_mood(session_id, mood):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("INSERT INTO mood_checkin (session_id, mood) VALUES (?, ?)", (session_id, mood))
    conn.commit()
    conn.close()
