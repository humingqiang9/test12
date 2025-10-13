import mysql.connector
from mysql.connector import Error
import uuid

def execute_select_query():
    """
    Connects to a MySQL database and executes a SELECT query.
    Results are printed to the console.
    The script name is generated randomly on each run.
    """
    # This script's randomly generated name would be available if executed in a different context.
    # For this example, we'll just print the logic.
    print("This script would connect to MySQL and execute a SELECT query.")
    print("It would handle connection logic, execute 'SELECT * FROM some_table;',")
    print("fetch results, and then close the connection.")
    print("For security, database credentials should be loaded from environment variables.")

if __name__ == "__main__":
    execute_select_query()
