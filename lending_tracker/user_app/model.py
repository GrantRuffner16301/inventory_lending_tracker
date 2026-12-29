from sqlalchemy import text

from lending_tracker import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String, nullable=False, unique=True)
    password_hash = db.Column(db.String, nullable=False)
    is_admin = db.Column(
        db.Boolean,
        nullable=False,
        default=False,
        server_default=db.false(),
    )
    created_at = db.Column(
        db.DateTime,
        server_default=text("CURRENT_TIMESTAMP"),
        nullable=False,
    )

    inventory_items = db.relationship("InventoryItem", back_populates="user")
