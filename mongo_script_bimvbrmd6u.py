import random
import string
from pymongo import MongoClient

# --- Configuration ---
MONGO_URI = "mongodb://localhost:27017/"  # Replace with your MongoDB URI
DB_NAME = "my_database"  # Replace with your database name
COLLECTION_NAME = "my_collection"  # Replace with your collection name

def generate_random_filename(length=10, prefix="mongo_script_", suffix=".py"):
    """Generates a random filename."""
    random_chars = ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(length))
    return f"{prefix}{random_chars}{suffix}"

def insert_document():
    """Connects to MongoDB and inserts a sample document."""
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]

    # Sample document to insert
    sample_doc = {
        "name": "John Doe",
        "age": 30,
        "city": "New York",
        "random_id": ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    }

    try:
        result = collection.insert_one(sample_doc)
        print(f"Document inserted with ID: {result.inserted_id}")
        return result.inserted_id
    except Exception as e:
        print(f"An error occurred while inserting the document: {e}")
        return None
    finally:
        client.close()

def save_script_to_random_file():
    """Saves this script's content to a new file with a random name."""
    this_file_path = __file__
    random_filename = generate_random_filename()
    
    try:
        with open(this_file_path, 'r') as source_file:
            script_content = source_file.read()

        with open(random_filename, 'w') as dest_file:
            dest_file.write(script_content)

        print(f"Script saved to: {random_filename}")
        return random_filename
    except Exception as e:
        print(f"An error occurred while saving the script: {e}")
        return None

if __name__ == "__main__":
    # Attempt to insert a document (will fail without a real MongoDB instance)
    doc_id = insert_document()
    
    # Regardless of the database operation, save the script to a random file.
    print("Saving script to a randomly named file...")
    saved_filename = save_script_to_random_file()
    if saved_filename:
        print(f"Successfully saved script as {saved_filename}.")
    else:
        print("Failed to save script to a random file.")
