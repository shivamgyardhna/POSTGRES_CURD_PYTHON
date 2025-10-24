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
def update_student(student_id, name, age, course):
    conn = get_connection()
    if conn is None:
        print("Failed to update student: No database connection.")
        return
    cur = conn.cursor()
    cur.execute("""
        UPDATE students
        SET name = %s, age = %s, course = %s
        WHERE id = %s
    """, (name, age, course, student_id)) 
    conn.commit()
    print("✅ Student updated successfully")
    cur.close()
    conn.close()

# Example
# update_student(1, "Shivam Singh")
