import sqlite3

# ثغرة 1: كلمة مرور مكشوفة (Hardcoded Secret)
SECRET_KEY = "Admin_Password_2026!" 

def get_user_data(username):
    db = sqlite3.connect("users.db")
    cursor = db.cursor()
    # ثغرة 2: SQL Injection (حقن الاستعلامات)
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()
