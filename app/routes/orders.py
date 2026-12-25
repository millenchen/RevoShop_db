from flask import Blueprint, jsonify, request
from app import db
from app.models.order import Order
from app.models.product import Product
from datetime import datetime

orders_bp = Blueprint("orders", __name__)

@orders_bp.route("/orders", methods=["GET"])
def get_orders():
    user_id = request.args.get("user_id")
    if not user_id:
        return jsonify({"error": "user_id is required"}), 400

    orders = Order.query.filter_by(user_id=user_id).all()
    return jsonify([o.to_dict() for o in orders])

@orders_bp.route("/orders/<uuid:order_id>", methods=["GET"])
def get_order(order_id):
    order = db.session.get(Order, order_id)
    if order is None:
        return jsonify({"error": "Order not found"}), 404
    return jsonify(order.to_dict(include_products=True))

@orders_bp.route("/orders", methods=["POST"])
def create_order():
    data = request.get_json()

    if not data or not data.get("user_id"):
        return jsonify({"error": "user_id is required"}), 400
    if not data.get("product_ids") or len(data["product_ids"]) == 0:
        return jsonify({"error": "product_ids is required"}), 400

    try:
        products = Product.query.filter(Product.id.in_(data["product_ids"])).all()
        if not products:
            return jsonify({"error": "No valid products found"}), 404

        total = sum(float(p.price) for p in products)

        order = Order(
            user_id=data["user_id"],
            status=data.get("status", "pending"),
            total_price=total,
            created_at=datetime.utcnow()
        )
        order.products = products
        db.session.add(order)
        db.session.commit()
        return jsonify(order.to_dict(include_products=True)), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@orders_bp.route("/orders/<uuid:order_id>", methods=["PUT"])
def update_order(order_id):
    order = db.session.get(Order, order_id)
    if order is None:
        return jsonify({"error": "Order not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body is required"}), 400

    try:
        if "status" in data:
            order.status = data["status"]
        if "total_price" in data:
            order.total_price = data["total_price"]

        db.session.commit()
        return jsonify(order.to_dict())
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@orders_bp.route("/orders/<uuid:order_id>", methods=["DELETE"])
def delete_order(order_id):
    order = db.session.get(Order, order_id)
    if order is None:
        return jsonify({"error": "Order not found"}), 404

    try:
        db.session.delete(order)
        db.session.commit()
        return jsonify({"message": "Order deleted successfully"})
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
