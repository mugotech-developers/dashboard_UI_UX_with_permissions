from functools import wraps
from flask_login import current_user
from flask import abort, render_template
from models import Page, UserPageAccess, PublicPageStatus


# =================================
# Protected page access
# =================================

def page_access(route_name):

    def decorator(f):

        @wraps(f)
        def wrapper(*args, **kwargs):

            page = Page.query.filter_by(route=route_name).first()

            if not page or not page.globally_enabled:
                abort(403)

            access = UserPageAccess.query.filter_by(
                user_id=current_user.id,
                page_id=page.id
            ).first()

            if access and not access.enabled:
                abort(403)

            return f(*args, **kwargs)

        return wrapper

    return decorator


# =================================
# Public page control
# =================================

def public_page_control(route_name):

    def decorator(f):

        @wraps(f)
        def wrapper(*args, **kwargs):

            page = PublicPageStatus.query.filter_by(
                route=route_name
            ).first()

            if page:

                if page.status == "maintenance":
                    return render_template("maintenance.html")

                if page.status == "coming_soon":
                    return render_template("coming_soon.html")

            return f(*args, **kwargs)

        return wrapper

    return decorator
