import sqlite3
from datetime import datetime

# Connect to database (check_same_thread=False is needed for python telegram bots using async libs like aiogram)
conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()

def create_tables():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id INTEGER UNIQUE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS water_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id INTEGER,
        amount INTEGER,
        date TEXT
    )
    """)

    conn.commit()

def add_user(telegram_id: int):
    """Adds a new user to the database if they don't already exist."""
    try:
        cursor.execute(
            "INSERT OR IGNORE INTO users (telegram_id) VALUES (?)",
            (telegram_id,)
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"Database error while adding user: {e}")

def log_water(telegram_id: int, amount: int):
    """Logs water intake for a user, using today's date."""
    today = datetime.now().strftime("%Y-%m-%d")
    try:
        cursor.execute(
            "INSERT INTO water_logs (telegram_id, amount, date) VALUES (?, ?, ?)",
            (telegram_id, amount, today)
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"Database error while logging water: {e}")

def get_today_stats(telegram_id: int) -> int:
    """Returns the total amount of water consumed by a user today."""
    today = datetime.now().strftime("%Y-%m-%d")
    try:
        cursor.execute(
            "SELECT SUM(amount) FROM water_logs WHERE telegram_id = ? AND date = ?",
            (telegram_id, today)
        )
        result = cursor.fetchone()
        return result[0] if result and result[0] is not None else 0
    except sqlite3.Error as e:
        print(f"Database error while getting stats: {e}")
        return 0

# Initialize the tables when module is imported
create_tables()