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
      
if __name__ == "__main__":
    conn = get_db_connection()
    if conn:
        print("Database connection established successfully.")
        conn.close()  
    else:
        print("Failed to establish database connection.")        