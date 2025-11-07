import sqlite3

DB_PATH = "mindmend.db"

def save_journal(session_id, entry):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS journals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT,
        entry TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )''')
    cur.execute("INSERT INTO journals (session_id, entry) VALUES (?, ?)", (session_id, entry))
    conn.commit()
    conn.close()

def prompt_journal_reflection():
    return "Would you like to write a short reflection about what you’re feeling? (Type 'journal: [your text]')"
