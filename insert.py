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
  

def insert_student(name, age, course):
    conn = get_db_connection()
    if conn is None:
        print("Failed to insert student: No database connection.")
        return

    cur = conn.cursor()
    cur.execute(
        "INSERT INTO students (name, age, course) VALUES (%s, %s, %s)",
        (name, age, course)
    )
    conn.commit()
    print("✅ Student added successfully")
    cur.close()
    conn.close()

# # Example
# insert_student("Ramesh Kumar", 22, "Computer Science")
# insert_student("Anita Singh", 21, "Mathematics")
# insert_student("Vikram Patel", 23, "Physics")
# insert_student("Neha Sharma", 20, "Chemistry")
# insert_student("Amit Joshi", 24, "Biology")
# insert_student("Pooja Verma", 22, "English Literature")
# insert_student("Sanjay Mehta", 25, "History")
# insert_student("Sanjay Mehta", 25, "History")