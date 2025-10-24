import psycopg2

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
  
def get_connection():
    return get_db_connection()

def fetch_students():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()
    for row in rows:
        print(row)
    cur.close()
    conn.close()

# fetch_students()
