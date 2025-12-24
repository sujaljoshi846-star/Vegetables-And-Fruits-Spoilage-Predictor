import mysql.connector
from mysql.connector import Error

def setup_database():
    """Initialize the MySQL database with required tables."""
    try:
        # Connect to MySQL server (without specifying database)
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='MySql@1546'
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database
            print("Creating database...")
            cursor.execute("CREATE DATABASE IF NOT EXISTS food_freshness_db")
            cursor.execute("USE food_freshness_db")
            print("[OK] Database 'food_freshness_db' created/verified")
            
            # Create users table
            print("Creating users table...")
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    email VARCHAR(255) NOT NULL UNIQUE,
                    password VARCHAR(255) NOT NULL
                )
            """)
            print("[OK] Users table created/verified")
            
            # Create predictions table
            print("Creating predictions table...")
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS predictions (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    user_id INT,
                    freshness_score INT,
                    shelf_life INT,
                    recommendation VARCHAR(255),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
                )
            """)
            print("[OK] Predictions table created/verified")
            
            # Insert test user
            print("Creating test user...")
            cursor.execute("""
                INSERT INTO users (email, password) VALUES ('test@example.com', 'test')
                ON DUPLICATE KEY UPDATE email = email
            """)
            connection.commit()
            print("[OK] Test user created/verified (test@example.com / test)")
            
            print("\n[SUCCESS] Database setup complete!")
            print("\nYou can now run: python app.py")
            
    except Error as e:
        print(f"[ERROR] {e}")
        return False
        
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("\n[OK] Database connection closed")
    
    return True

if __name__ == "__main__":
    setup_database()
