from app import db
from app.models.order_items import order_items
import uuid

class Order(db.Model):
    __tablename__ = "orders"

    id          = db.Column(db.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id     = db.Column(db.UUID(as_uuid=True), db.ForeignKey("users.id"), nullable=False)
    status      = db.Column(db.String(20), nullable=False, default="pending")
    total_price = db.Column(db.Numeric, nullable=False, default=0)
    created_at  = db.Column(db.DateTime)

    products = db.relationship("Product", secondary=order_items, backref="orders")
