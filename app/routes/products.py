from flask import Blueprint, jsonify

products_bp = Blueprint("products", __name__)

PRODUCTS = [
    {"id": 1, "name": "Wireless Earbuds Pro",    "price": 499000, "stock": 80},
    {"id": 2, "name": "Mechanical Keyboard TKL", "price": 850000, "stock": 40},
    {"id": 3, "name": "Slim Chino Pants",         "price": 279000, "stock": 60},
    {"id": 4, "name": "Cotton Oversized Tee",     "price": 149000, "stock": 200},
    {"id": 5, "name": "Leather Sneakers",         "price": 599000, "stock": 35},
]

@products_bp.route("/products", methods=["GET"])
def get_products():
    return jsonify(PRODUCTS)

@products_bp.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if product is None:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product)
