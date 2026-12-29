"""Pages for managing users"""

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from werkzeug.security import generate_password_hash

from decorators import admin_required
from models import User, db

users = Blueprint("users", __name__)

ROLES = ["regular", "admin"] # the only allowed roles

# Return an error message, or none if the details are valid
def validate_user(name, email, password, user):
    if not name or len(name) > 30:
        return "Enter a name of up to 30 characters"
    if "@" not in email or len(email) > 120:
        return "Enter a valid email address"
    if user.id is None and not password:
        return "Enter a password"
    if password and len(password) < 8:
        return "Password must be at least 8 characters"
    match = User.query.filter_by(email=email).first()
    if match and match.id != user.id:
        return "That email address exists already"
    return None

# Show the form, and save it when its been submitted. This is used for adding and editing
def save_user(user):
    is_admin = current_user.role == "admin"
    can_set_password = is_admin or user.id is None or user.id == current_user.id

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "") if can_set_password else ""

        role = request.form.get("role", user.role) if is_admin else user.role

        error = validate_user(name, email, password, user)
        if not error and role not in ROLES:
            error = "Choose a valid role"
        if not error and user.id == current_user.id and role != user.role:
            error = "You cannot change your own role"

        if error:
            flash(error)
        else:
            user.name = name
            user.email = email
            user.role = role
            if password:
                user.password_hash = generate_password_hash(password)
            db.session.add(user)
            db.session.commit()
            flash("User saved successfully")
            return redirect(url_for("users.list_users"))

    return render_template("user_form.html", user=user, roles=ROLES, can_set_password=can_set_password)

@users.route("/users")
@login_required
#show all users and password hashes are never shown
def list_users():
    all_users = User.query.order_by(User.name).all()
    return render_template("users.html", users=all_users)

@users.route("/users/new", methods=["GET", "POST"])
@login_required
# Add a new user
def new_user():
    return save_user(User(name="", email="", role="regular"))

@users.route("/users/<int:user_id>/edit", methods=["GET", "POST"])
@login_required
# change a user
def edit_user(user_id):
    user = db.get_or_404(User, user_id)
    if user.role == "admin" and current_user.role != "admin":
        abort(403)
    return save_user(user)

@users.route("/users/<int:user_id>/delete", methods=["POST"])
@login_required
@admin_required
def delete_user(user_id):
    user = db.get_or_404(User, user_id)
    if user.id == current_user.id:
        flash("You cannot delete your own account.")
    elif user.tickets:
        flash("This user has tickets, so they cannot be deleted")
    else:
        db.session.delete(user)
        db.session.commit()
        flash("User deleted successfully")
    return redirect(url_for("users.list_users"))