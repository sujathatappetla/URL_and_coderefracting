import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="user_name",
        password="your_password",
        database="database_name"
    )
# Usage example
conn = get_db_connection()
cursor = conn.cursor()  # ✅ This is where you get a cursor

cursor.execute("SELECT * FROM users")  # ✅ Execute queries using the cursor

rows = cursor.fetchall()
for row in rows:
    print(row)

cursor.close()
conn.close()