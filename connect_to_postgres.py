import psycopg2
from psycopg2 import sql

def connect_to_db():
    """
    Connects to a PostgreSQL database using psycopg2.
    Replace the connection parameters with your actual database credentials.
    """
    try:
        # Connection parameters - replace these with your actual database details
        connection_params = {
            'host': 'localhost',  # e.g., 'localhost' or an IP address
            'database': 'your_database_name',
            'user': 'your_username',
            'password': 'your_password',
            'port': '5432'        # Default PostgreSQL port
        }

        # Establish the connection
        conn = psycopg2.connect(**connection_params)

        # Create a cursor object
        cur = conn.cursor()

        # Execute a simple query to test the connection
        cur.execute('SELECT version();')
        db_version = cur.fetchone()
        print(f"Connected to PostgreSQL database. Version: {db_version[0]}")

        # Close the cursor and connection
        cur.close()
        conn.close()

        return conn  # Returning the connection object in case further operations are needed

    except psycopg2.OperationalError as e:
        print(f"Error connecting to PostgreSQL database: {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None

if __name__ == "__main__":
    connection = connect_to_db()
    if connection:
        print("Database connection was successful!")
    else:
        print("Failed to establish a database connection.")