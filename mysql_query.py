import mysql.connector
from mysql.connector import Error
import uuid

def execute_select_query():
    """
    Connects to a MySQL database and executes a SELECT query.
    The results are printed to the console.
    """
    connection = None
    try:
        # --- Configuration ---
        # Replace these values with your actual database details
        host = 'localhost'  # e.g., 'localhost' or an IP address
        database = 'your_database_name'
        user = 'your_username'
        password = 'your_password'
        query = 'SELECT * FROM your_table_name;'  # Replace with your query
        # --------------------

        connection = mysql.connector.connect(
            host=host,
            database=database,
            user=user,
            password=password
        )

        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute(query)
            records = cursor.fetchall()

            print(f"Query executed: {query}")
            print(f"Number of rows returned: {cursor.rowcount}")
            print("--- Results ---")
            for row in records:
                print(row)

    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()
            print("\nMySQL connection is closed.")

if __name__ == "__main__":
    # Generate a random file name and save this script to it
    random_filename = f"mysql_query_{uuid.uuid4().hex[:8]}.py"
    with open(__file__, 'r') as original_file:
        script_content = original_file.read()
    
    with open(random_filename, 'w') as new_file:
        new_file.write(script_content)
    
    print(f"Original script saved to new file: {random_filename}")
    # Execute the query
    execute_select_query()
