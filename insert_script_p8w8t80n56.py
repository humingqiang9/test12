import pymongo

# Connect to MongoDB
client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["test_database"]
collection = db["test_collection"]

# Define the document to insert
document = {
    "name": "John Doe",
    "age": 30,
    "city": "New York",
    "random_id": "6394"
}

# Insert the document
result = collection.insert_one(document)
print(f"Document inserted with ID: {result.inserted_id}")

# Close the connection
client.close()
