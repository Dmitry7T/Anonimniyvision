import sqlite3
from datetime import datetime
from dateutil.relativedelta import relativedelta

File_db = 'telegram_users.db'

def create_table():
    conn = sqlite3.connect(File_db)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admin (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username_id TEXT UNIQUE NOT NULL,
            date TEXT UNIQUE,
            messages INTEGER
                   )""")
    conn.commit()
    conn.close()


def add_user(username_id):
    conn = sqlite3.connect(File_db)
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (username_id, date, messages) VALUES (?, ?, ?)", 
               (username_id, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), 0))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        conn.close()
        return False

def get_user_by_username_id(username_id):
    conn = sqlite3.connect(File_db)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM users WHERE username_id = ?", (username_id,))
    user_data = cursor.fetchone()
    
    conn.close()
    
    return user_data

def update_user_messages(username_id, messages, date):
    conn = sqlite3.connect(File_db)
    cursor = conn.cursor()

    cursor.execute(""" 
    UPDATE users
    SET date = ?, messages = ?
    WHERE username_id = ? 
    """, (date.strftime("%Y-%m-%d %H:%M:%S"), messages, username_id))

    conn.commit()
    conn.close()