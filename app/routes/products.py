from flask import Blueprint, jsonify, request
from app import db
from app.models.product import Product
from app.models.order import Order

products_bp = Blueprint("products", __name__)

@products_bp.route("/products", methods=["GET"])
def get_products():
    products = Product.query.all()
    return jsonify([p.to_dict() for p in products])

@products_bp.route("/products/<uuid:product_id>", methods=["GET"])
def get_product(product_id):
    product = db.session.get(Product, product_id)
    if product is None:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product.to_dict())

@products_bp.route("/products", methods=["POST"])
def create_product():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body is required"}), 400
    if not data.get("name"):
        return jsonify({"error": "name is required"}), 400
    if not data.get("price"):
        return jsonify({"error": "price is required"}), 400
    if not data.get("category_id"):
        return jsonify({"error": "category_id is required"}), 400
    if float(data["price"]) < 0:
        return jsonify({"error": "price must be a positive number"}), 400

    try:
        product = Product(
            name=data["name"],
            price=data["price"],
            stock=data.get("stock", 0),
            category_id=data["category_id"]
        )
        db.session.add(product)
        db.session.commit()
        return jsonify(product.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@products_bp.route("/products/<uuid:product_id>", methods=["PUT"])
def update_product(product_id):
    product = db.session.get(Product, product_id)
    if product is None:
        return jsonify({"error": "Product not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body is required"}), 400
    if "price" in data and float(data["price"]) < 0:
        return jsonify({"error": "price must be a positive number"}), 400

    try:
        if "name" in data:
            product.name = data["name"]
        if "price" in data:
            product.price = data["price"]
        if "stock" in data:
            product.stock = data["stock"]
        if "category_id" in data:
            product.category_id = data["category_id"]

        db.session.commit()
        return jsonify(product.to_dict())
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@products_bp.route("/products/<uuid:product_id>", methods=["DELETE"])
def delete_product(product_id):
    product = db.session.get(Product, product_id)
    if product is None:
        return jsonify({"error": "Product not found"}), 404

    # Block delete if product has active orders
    active_orders = Order.query.filter(
        Order.products.any(id=product_id),
        Order.status.in_(["pending", "paid", "shipped"])
    ).first()

    if active_orders:
        return jsonify({"error": "Cannot delete product with active orders"}), 409

    try:
        db.session.delete(product)
        db.session.commit()
        return jsonify({"message": "Product deleted successfully"})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
