from flask import Blueprint, flash, redirect, render_template, request, url_for
from werkzeug.security import generate_password_hash

from models import User, db

auth = Blueprint("auth", __name__) # this will grop the login-related pages

def validate_registration(name, email, password):
    """Return an error message, or None if the details are valid."""
    if not name or len(name) > 30:
        return "Enter a name of up to 30 characters."
    if "@" not in email or len(email) > 120:
        return "Enter a valid email address that is up to 120 characters."
    if len(password) < 8:
        return "Password must be at least 8 characters long."
    if User.query.filter_by(email=email).first():
        return "That email address exists already."
    return None

@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST": # the form has been submitted
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"]

        error = validate_registration(name, email, password)
        if error:
            flash(error)
        else:
            # Store a scrambled (hashed) password, not the original password
            user = User(name=name, email=email, password_hash=generate_password_hash(password))
            db.session.add(user)
            db.session.commit()
            flash("You have now registered successfully.")
            return redirect(url_for("auth.register"))

    return render_template("register.html")
        