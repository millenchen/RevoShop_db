from app import db
import uuid

class Product(db.Model):
    __tablename__ = "products"

    id          = db.Column(db.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    category_id = db.Column(db.UUID(as_uuid=True), db.ForeignKey("categories.id"), nullable=False)
    name        = db.Column(db.String(100), nullable=False)
    price       = db.Column(db.Numeric, nullable=False)
    stock       = db.Column(db.Integer)
