from app import db
from datetime import datetime
import uuid

class User(db.Model):
    __tablename__ = "users"

    id            = db.Column(db.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username      = db.Column(db.String(100), nullable=False)
    email         = db.Column(db.String(225), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)
    role          = db.Column(db.String(50), nullable=False, server_default="customer")

    orders = db.relationship("Order", backref="user")

    def to_dict(self):
        return {
            "id":         str(self.id),
            "username":   self.username,
            "email":      self.email,
            "role":       self.role,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
