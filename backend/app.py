from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

products = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 50000,
        "description": "High performance laptop",
        "image": "https://placehold.co/300x200?text=Laptop"
    },
    {
        "id": 2,
        "name": "Headphones",
        "price": 2000,
        "description": "Wireless headphones",
        "image": "https://placehold.co/300x200?text=Headphones"
    },
    {
        "id": 3,
        "name": "Smartphone",
        "price": 25000,
        "description": "Latest smartphone",
        "image": "https://placehold.co/300x200?text=Smartphone"
    },
    {
        "id": 4,
        "name": "Smart Watch",
        "price": 3500,
        "description": "Fitness tracking watch",
        "image": "https://placehold.co/300x200?text=Smart+Watch"
    }

]

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to our E-commerce Application!",
        "status": "Application is running"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

@app.route("/api/products")
def get_products():
    return jsonify(products)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)