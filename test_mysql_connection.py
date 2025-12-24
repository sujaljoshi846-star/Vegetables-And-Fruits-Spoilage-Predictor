import mysql.connector
from mysql.connector import Error

# Test different password possibilities
passwords_to_try = [
    'MySq;@1546',
    'MySQL@1546',
    'MySql@1546',
    'mysql@1546',
    # Add your actual password here if different
]

def test_connection(password):
    """Test MySQL connection with given password."""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password=password
        )
        
        if connection.is_connected():
            print(f"SUCCESS! Password works: {password}")
            connection.close()
            return True
    except Error as e:
        print(f"Failed with password '{password}': Access denied")
        return False

print("Testing MySQL connection...")
print("=" * 50)

success = False
for pwd in passwords_to_try:
    if test_connection(pwd):
        success = True
        break

if not success:
    print("\n" + "=" * 50)
    print("None of the passwords worked!")
    print("\nPlease verify your MySQL root password by:")
    print("1. Opening MySQL Workbench")
    print("2. Or checking your MySQL configuration")
    print("3. Or try resetting your MySQL root password")
