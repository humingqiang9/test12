import psycopg2
from psycopg2 import sql

def connect_to_db():
    """Connects to the PostgreSQL database."""
    try:
        # Connection parameters - replace these with your actual database credentials
        connection_params = {
            'host': 'localhost',  # or your database server address
            'database': 'your_database_name',
            'user': 'your_username',
            'password': 'your_password',
            'port': '5432'        # default PostgreSQL port
        }

        connection = psycopg2.connect(**connection_params)
        print("Successfully connected to the database!")
        return connection

    except psycopg2.OperationalError as e:
        print(f"Error connecting to database: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None

def main():
    conn = connect_to_db()
    if conn:
        # Example: Create a cursor and execute a simple query
        cursor = conn.cursor()
        cursor.execute("SELECT version();")
        db_version = cursor.fetchone()
        print(f"PostgreSQL Database Version: {db_version[0]}")

        # Close the cursor and connection
        cursor.close()
        conn.close()
        print("Database connection closed.")

if __name__ == "__main__":
    main()