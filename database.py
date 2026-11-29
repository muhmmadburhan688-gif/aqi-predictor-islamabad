import sqlite3
import bcrypt

def get_db():
    conn = sqlite3.connect("users.db")
    conn.execute("""CREATE TABLE IF NOT EXISTS users
        (id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE, password TEXT)""")
    return conn

def signup_user(name, email, password):
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    try:
        conn = get_db()
        conn.execute("INSERT INTO users (name, email, password) VALUES (?,?,?)", (name, email, hashed))
        conn.commit()
        conn.close()
        return True, "Account created! Please login."
    except:
        return False, "Email already exists!"

def login_user(email, password):
    conn = get_db()
    row = conn.execute("SELECT name, password FROM users WHERE email=?", (email,)).fetchone()
    conn.close()
    if row and bcrypt.checkpw(password.encode(), row[1].encode()):
        return True, row[0]
    return False, "Invalid email or password!"