import os
import mysql.connector


# ---------- DATABASE CONNECTION ----------
def get_db_connection():
    """Create a MySQL connection using environment variables.

    Set MYSQL_HOST, MYSQL_USER, MYSQL_PASS, MYSQL_DB in your environment.
    Defaults: host=localhost, user=root, password=12345, database=food_freshness_db
    """
    host = os.getenv("MYSQL_HOST", "localhost")
    user = os.getenv("MYSQL_USER", "root")
    password = os.getenv("MYSQL_PASS", "MySql@1546")
    database = os.getenv("MYSQL_DB", "food_freshness_db")

    return mysql.connector.connect(
        host=host,
        user=user,
        password=password,
        database=database
    )
