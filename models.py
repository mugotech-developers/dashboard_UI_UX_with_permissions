from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))
    is_admin = db.Column(db.Boolean, default=False)

class Page(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    route = db.Column(db.String(100), unique=True)
    globally_enabled = db.Column(db.Boolean, default=True)

class UserPageAccess(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    page_id = db.Column(db.Integer, db.ForeignKey("page.id"))
    enabled = db.Column(db.Boolean, default=True)

class PublicPageStatus(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    route = db.Column(db.String(100), unique=True)
    status = db.Column(db.String(50), default="live")
class ActivityLog(db.Model):
    __tablename__ = "activity_log"

    id = db.Column(db.Integer, primary_key=True)
    user = db.Column(db.String(100))
    action = db.Column(db.String(200))
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
