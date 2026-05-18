from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime
import uuid

db = SQLAlchemy()


# ENUM ról
class UserRole:
    GUEST = "guest"
    USER = "user"
    PREMIUM = "premium"
    ADMIN = "admin"


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    password_hash = db.Column(db.String(255), nullable=False)

    role = db.Column(db.String(20), default=UserRole.USER, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # zabezpieczenie brute force
    failed_logins = db.Column(db.Integer, default=0)
    last_failed_login = db.Column(db.DateTime)

    photos = db.relationship("Photo", backref="user", lazy=True)

    def is_admin(self):
        return self.role == UserRole.ADMIN

    def is_premium(self):
        return self.role == UserRole.PREMIUM


class Photo(db.Model):
    __tablename__ = "photos"

    id = db.Column(db.Integer, primary_key=True)

    # UUID zamiast nazwy pliku → ochrona przed Path Traversal
    filename = db.Column(db.String(255), unique=True, nullable=False)

    original_filename = db.Column(db.String(255))

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    is_public = db.Column(db.Boolean, default=True)

    def generate_filename(self, extension):
        return f"{uuid.uuid4()}.{extension}"