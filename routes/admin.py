from flask import Blueprint, jsonify
from flask_login import login_required, current_user
from models import db, Page, PublicPageStatus, ActivityLog

admin_bp = Blueprint("admin", __name__)

# Toggle protected page
@admin_bp.route("/api/toggle_page/<int:id>")
@login_required
def api_toggle_page(id):
    if not current_user.is_admin:
        return jsonify(success=False)

    page = Page.query.get_or_404(id)
    page.globally_enabled = not page.globally_enabled

    log = ActivityLog(
        user=current_user.username,
        action=f"Toggled protected page: {page.name}"
    )
    db.session.add(log)
    db.session.commit()

    return jsonify(success=True)

# Toggle public page
@admin_bp.route("/api/toggle_public/<int:id>/<mode>")
@login_required
def api_toggle_public(id, mode):
    if not current_user.is_admin:
        return jsonify(success=False)

    page = PublicPageStatus.query.get_or_404(id)
    page.status = mode

    log = ActivityLog(
        user=current_user.username,
        action=f"Public page '{page.route}' → {mode}"
    )
    db.session.add(log)
    db.session.commit()

    return jsonify(success=True)
