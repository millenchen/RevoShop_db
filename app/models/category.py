from app import db
import uuid

class Category(db.Model):
    __tablename__ = "categories"

    id          = db.Column(db.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name        = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text)

    products = db.relationship("Product", backref="category")

    def to_dict(self, include_products=False):
        data = {
            "id":          str(self.id),
            "name":        self.name,
            "description": self.description
        }
        if include_products:
            data["products"] = [p.to_dict() for p in self.products]
        return data
