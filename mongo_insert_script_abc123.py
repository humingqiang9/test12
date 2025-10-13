import random
from pymongo import MongoClient

# Generate a random collection name
random_collection_name = f"test_collection_{random.randint(1000, 9999)}"

# Connect to MongoDB (assumes a local instance or adjust connection string)
client = MongoClient('mongodb://localhost:27017/')
db = client['test_database']
collection = db[random_collection_name]

# Document to insert
document = {
    "name": "John Doe",
    "age": 30,
    "city": "New York",
    "random_id": random.randint(1, 100000)
}

# Insert the document
result = collection.insert_one(document)

print(f"Document inserted with ID: {result.inserted_id} into collection: {random_collection_name}")

# Close the connection
client.close()
