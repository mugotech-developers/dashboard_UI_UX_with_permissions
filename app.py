from flask import Flask, render_template
from flask_login import LoginManager
from werkzeug.security import generate_password_hash

from config import Config
from models import db, User, Page, PublicPageStatus

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = "auth.login"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ======================
# AUTO INITIALIZATION
# ======================

def initialize_app():

    db.create_all()

    # Admin user
    admin = User.query.filter_by(username="admin").first()

    if not admin:
        admin = User(
            username="admin",
            password=generate_password_hash("admin123"),
            is_admin=True
        )
        db.session.add(admin)

    # Protected pages
    pages = [
        ("Reports", "reports"),
        ("Analytics", "analytics"),
    ]

    for name, route in pages:
        if not Page.query.filter_by(route=route).first():
            db.session.add(Page(name=name, route=route))

    # Public pages
    public_routes = ["home", "landing"]

    for route in public_routes:
        if not PublicPageStatus.query.filter_by(route=route).first():
            db.session.add(PublicPageStatus(route=route))

    db.session.commit()


# ======================
# ROUTES
# ======================

from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.pages import pages_bp

app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(pages_bp)

@app.errorhandler(403)
def forbidden(e):
    return render_template("forbidden.html"), 403


with app.app_context():
    initialize_app()

if __name__ == "__main__":
    app.run(debug=True)
