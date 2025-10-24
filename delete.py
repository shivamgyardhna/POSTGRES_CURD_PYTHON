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

def delete_student(student_id):
    conn = get_connection()
    if conn is None:
        print("Failed to delete student: No database connection.")
        return
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE id = %s", (student_id,))
    conn.commit()
    print("🗑️ Student deleted successfully")
    cur.close()
    conn.close()

# Example
# delete_student(8)
