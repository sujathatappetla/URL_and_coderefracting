from database import get_db_connection
from utils import hash_password

conn = get_db_connection()
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        email VARCHAR(100) NOT NULL,
        password VARCHAR(255) NOT NULL
    )
''')

cursor.executemany("""
    INSERT INTO users (name, email, password) VALUES (%s, %s, %s)
""", [
    ("John Doe", "john@example.com", hash_password("password123")),
    ("Jane Smith", "jane@example.com", hash_password("secret456")),
    ("Bob Johnson", "bob@example.com", hash_password("qwerty789")),
])

conn.commit()
cursor.close()
conn.close()

print("DB initialized")
