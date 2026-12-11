from app import db
import uuid

order_items = db.Table(
    "order_items",
    db.Column("order_id",   db.UUID(as_uuid=True), db.ForeignKey("orders.id"),   nullable=False),
    db.Column("product_id", db.UUID(as_uuid=True), db.ForeignKey("products.id"), nullable=False),
    db.Column("quantity",   db.Integer, nullable=False),
    db.Column("unit_price", db.Numeric, nullable=False),
)
