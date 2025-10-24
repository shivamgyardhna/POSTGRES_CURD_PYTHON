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
  
def get_student_by_id(id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, age, course FROM students WHERE id = %s", (id,))
    row = cur.fetchone()
    conn.close()
    if row:
        return {'id': row[0], 'name': row[1], 'age': row[2], 'course': row[3]}
    return None
  