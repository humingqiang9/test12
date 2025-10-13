import random
from pymongo import MongoClient

# Connect to MongoDB (assumes a local instance or one configured via environment variables)
# Using a default local connection string for demonstration
client = MongoClient('mongodb://localhost:27017/')

# Access a database (it will be created if it doesn't exist)
db = client['sample_database']

# Access a collection (it will be created if it doesn't exist)
collection = db['sample_collection']

# Define a document to insert
document = {
    "name": "John Doe",
    "age": 30,
    "city": "New York",
    "random_id": random.randint(1000, 9999)  # Adding a random element as requested
}

# Insert the document into the collection
result = collection.insert_one(document)

# Print the ID of the inserted document
print(f"Document inserted with ID: {result.inserted_id}")

# Close the connection
client.close()
