import mysql.connector
import uuid

# Generate a random file name
random_filename = f"query_result_{uuid.uuid4().hex}.txt"

# Database configuration - Update these values
config = {
    'user': 'your_username',
    'password': 'your_password',
    'host': 'localhost',
    'database': 'your_database',
    'raise_on_warnings': True
}

try:
    # Establish the connection
    cnx = mysql.connector.connect(**config)
    cursor = cnx.cursor()

    # Define your SELECT query here
    query = "SELECT * FROM your_table LIMIT 5;"
    cursor.execute(query)

    # Fetch all results
    rows = cursor.fetchall()

    # Optionally, get column names
    columns = [desc[0] for desc in cursor.description]

    # Write results to the randomly named file
    with open(random_filename, 'w') as f:
        # Write column headers
        f.write('\t'.join(columns) + '\n')
        # Write rows
        for row in rows:
            f.write('\t'.join(map(str, row)) + '\n')

    print(f"Query results saved to {random_filename}")

except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    # Close connections
    if 'cursor' in locals():
        cursor.close()
    if 'cnx' in locals() and cnx.is_connected():
        cnx.close()
        print("MySQL connection is closed.")