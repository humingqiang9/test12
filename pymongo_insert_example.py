import random
from pymongo import MongoClient

# Connect to MongoDB (assumes MongoDB is running locally on default port 27017)
client = MongoClient('mongodb://localhost:27017/')

# Access a database (creates it if it doesn't exist)
db = client['example_db']

# Access a collection (creates it if it doesn't exist)
collection = db['example_collection']

# Create a sample document to insert
document_to_insert = {
    "name": "John Doe",
    "age": 30,
    "city": "New York",
    "random_id": random.randint(1000, 9999)  # Add a random number to make each run unique
}

try:
    # Insert the document into the collection
    result = collection.insert_one(document_to_insert)
    print(f"Document inserted successfully with ID: {result.inserted_id}")
except Exception as e:
    print(f"An error occurred while inserting the document: {e}")

# Close the MongoDB connection
client.close()
