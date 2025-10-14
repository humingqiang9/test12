from fastapi import FastAPI

app = FastAPI()

@app.post("/items/")
async def create_item(data: dict):
    # Process the received data
    print(f"Received data: {data}")
    # Here you could save it to a database, file, etc.
    return {"message": "Item received", "data": data}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)