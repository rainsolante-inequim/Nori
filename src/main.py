import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "nori.db"



def connect():
    db = sqlite3.connect(DB_PATH)
    db.execute("CREATE TABLE IF NOT EXISTS memories (id INTEGER PRIMARY KEY" \
    ", text TEXT NOT NULL)")
    return db


def reply(db, message):
    if message.startswith("remember "):
        text = message.removeprefix("remember ")
        with db:
            db.execute("INSERT INTO memories (text) VALUES (?)", (text,))
        return "Saved"
    if message == "memories":
        rows = db.execute("SELECT id, text FROM memories").fetchall()
        return "\n".join(f"{i}. {t}" for i, t in rows) or "Nothing saved yet."
    return f"You said: {message}"


def main():
    db = connect()
    print("Nori is fine...try to stop me")
    while True:
        message = input("Rinnie: ")
        if message == "stop":
            break
        print("Nori:", reply(db, message))
    db.close()

if __name__=="__main__":
    main()