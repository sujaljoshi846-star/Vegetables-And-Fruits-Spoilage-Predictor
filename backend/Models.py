import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash
from config import MYSQL_CONFIG

def get_db():
    return mysql.connector.connect(**MYSQL_CONFIG)

def create_user(email, password):
    db = get_db()
    cursor = db.cursor()
    hashed = generate_password_hash(password)

    try:
        cursor.execute(
            "INSERT INTO users (email, password) VALUES (%s, %s)",
            (email, hashed)
        )
        db.commit()
        return True
    except:
        return False

def validate_user(email, password):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM users WHERE email=%s",
        (email,)
    )
    user = cursor.fetchone()

    if user and check_password_hash(user["password"], password):
        return True
    return False
