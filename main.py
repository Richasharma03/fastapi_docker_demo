from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello Docker"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/users")
def users():
    return [
        {"id": 1, "name": "Richa"},
        {"id": 2, "name": "John"}
    ]
    
@app.get("/products")
def products():
    return [
        {"id": 1, "name": "Laptop"},
        {"id": 2, "name": "Phone"}
    ]