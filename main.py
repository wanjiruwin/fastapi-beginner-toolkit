from fastapi import FastAPI

app = FastAPI()

# Home route
@app.get("/")
def home():
    return {"message": "Hello World 🚀"}

# Test route
@app.get("/test")
def test():
    return {"message": "FastAPI is working 🔥"}

# NEW 1: Dynamic greeting
@app.get("/greet/{name}")
def greet(name: str):
    return {"message": f"Hello {name} 👋"}

# NEW 2: Simple calculator
@app.get("/add")
def add(a: int, b: int):
    return {"result": a + b}

# NEW 3: Fake product data
@app.get("/product")
def get_product():
    return {
        "name": "Laptop",
        "price": 800,
        "in_stock": True
    }

# NEW 4: List of items
@app.get("/items")
def get_items():
    return ["Tyres", "Batteries", "Oil", "Brakes"]

