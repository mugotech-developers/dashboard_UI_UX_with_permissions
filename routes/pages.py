from flask import Blueprint, render_template
from flask_login import login_required
from decorators import page_access, public_page_control
from models import Page, PublicPageStatus,ActivityLog


pages_bp = Blueprint("pages", __name__)

@pages_bp.route("/dashboard")
@login_required
def dashboard():
    pages = Page.query.all()
    public_pages = PublicPageStatus.query.all()
    return render_template("dashboard.html", pages=pages, public_pages=public_pages)


@pages_bp.route("/reports")
@login_required
@page_access("reports")
def reports():
    return "📊 Reports Page"


@pages_bp.route("/analytics")
@login_required
@page_access("analytics")
def analytics():
    return "📈 Analytics Page"


# PUBLIC PAGES

@pages_bp.route("/home")
@public_page_control("home")
def home():
    return "🏠 Public Home Page"


@pages_bp.route("/landing")
@public_page_control("landing")
def landing():
    return "🚀 Landing Page"



@pages_bp.route("/activity")
@login_required
def activity():
    logs = ActivityLog.query.order_by(ActivityLog.timestamp.desc()).limit(50)
    return render_template("activity.html", logs=logs)