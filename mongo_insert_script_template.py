import random
import string
from pymongo import MongoClient

# --- Configuration ---
MONGO_URI = "mongodb://localhost:27017/"  # Update this URI if your MongoDB is elsewhere
DATABASE_NAME = "test_database"
COLLECTION_NAME = "test_collection"

def generate_random_filename(length=10):
    """Generates a random filename with a .py extension."""
    letters = string.ascii_lowercase + string.digits
    random_part = ''.join(random.choice(letters) for i in range(length))
    return f"insert_script_{random_part}.py"

def create_insert_script():
    """Creates the content for the insert script."""
    script_content = f'''import pymongo

# Connect to MongoDB
client = pymongo.MongoClient("{MONGO_URI}")
db = client["{DATABASE_NAME}"]
collection = db["{COLLECTION_NAME}"]

# Define the document to insert
document = {{
    "name": "John Doe",
    "age": 30,
    "city": "New York",
    "random_id": "{random.randint(1000, 9999)}"
}}

# Insert the document
result = collection.insert_one(document)
print(f"Document inserted with ID: {{result.inserted_id}}")

# Close the connection
client.close()
'''
    return script_content

if __name__ == "__main__":
    # Generate the script content
    script_code = create_insert_script()
    
    # Generate a random filename
    filename = generate_random_filename()
    
    # Write the script to the randomly named file
    with open(filename, 'w') as f:
        f.write(script_code)
    
    print(f"Python script created: {{filename}}")