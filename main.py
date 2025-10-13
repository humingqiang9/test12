from fastapi import FastAPI
import uuid

app = FastAPI()

@app.post("/data/")
async def receive_data():
    # Generate a random filename
    random_filename = f"output_{uuid.uuid4().hex}.py"
    
    # Example content to save
    content_to_save = '''# This is a randomly generated file.
print("Hello from the generated file!")'''

    # Write the content to the file
    with open(random_filename, 'w') as f:
        f.write(content_to_save)
    
    return {"message": f"Data saved successfully to {random_filename}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)