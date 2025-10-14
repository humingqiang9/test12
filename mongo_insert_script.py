"""
This script demonstrates how to insert a document into a MongoDB collection using PyMongo.
It connects to a local MongoDB instance, selects a database and collection,
creates a document, and inserts it.
"""

import pymongo
import random
import string

# Generate a random filename for the script itself
random_script_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + '.py'
print(f"This script is saved as: {random_script_name}")

# Connect to MongoDB (assumes MongoDB is running locally on default port 27017)
try:
    client = pymongo.MongoClient("mongodb://localhost:27017/")
    # Access a database (creates it if it doesn't exist)
    db = client["sample_db"]
    # Access a collection (creates it if it doesn't exist)
    collection = db["sample_collection"]

    # Define a document to insert
    document = {
        "name": "John Doe",
        "age": 30,
        "city": "New York",
        "random_script_name": random_script_name
    }

    # Insert the document into the collection
    result = collection.insert_one(document)

    print(f"Document inserted successfully with ID: {result.inserted_id}")

    # Close the MongoDB connection
    client.close()

except Exception as e:
    print(f"An error occurred: {e}")
