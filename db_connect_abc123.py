import psycopg2
from psycopg2 import sql

def connect_to_db():
  """Connects to the PostgreSQL database."""
  try:
    # Replace these connection details with your actual database credentials
    connection = psycopg2.connect(
        host="localhost",      # e.g., "localhost" or an IP address
        database="your_db_name", # Replace with your database name
        user="your_username",    # Replace with your database username
        password="your_password" # Replace with your database password
    )
    return connection
  except psycopg2.OperationalError as e:
    print(f"Error connecting to PostgreSQL: {e}")
    return None

if __name__ == "__main__":
    conn = connect_to_db()
    if conn:
        print("Connected to PostgreSQL database!")
        # Example: Execute a simple query
        cursor = conn.cursor()
        cursor.execute('SELECT version();')
        db_version = cursor.fetchone()
        print(f"PostgreSQL Database Version: {db_version[0]}")
        cursor.close()
        conn.close()
        print("Connection closed.")
    else:
        print("Failed to connect to the database.")