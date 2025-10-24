import psycopg2
import sys

def get_db_connection():
    """Establishes and returns a connection to the PostgreSQL database."""
    try:
        connection = psycopg2.connect(
            dbname="library_db",
            user="postgres",
            password="root",
            host="localhost",
            port="5432"
        )
        return connection
    except psycopg2.Error as e:
        print("Error connecting to the database:", e)
        return None
  

def create_table():
    conn = get_db_connection()
    if conn is None:
        print("Failed to create table: No database connection.")
        return

    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            age INT,
            course VARCHAR(50)
        )
    """)
    conn.commit()
    print("✅ Table created successfully")
    cur.close()
    conn.close()

create_table()
