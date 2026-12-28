"""Pages for registrering and logging in and logging out."""

# Flask tools for pages, forms and messages
from flask import Blueprint, flash, redirect, render_template, request, url_for
# Flask login tools for remembering who is logged in
from flask_login import login_required, login_user, logout_user
# This is the tools for hashing passwords and to also check them
from werkzeug.security import check_password_hash, generate_password_hash

#The Users Table and database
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
    return None # This only happens if there are no problems found

# GET shows the form, POST receives whatever was submitted into it
@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST": # the form has been submitted
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"]

        error = validate_registration(name, email, password)
        if error:
            flash(error) # to show the user what went wrong
        else:
            # Store a scrambled (hashed) password, not the original password
            user = User(name=name, email=email, password_hash=generate_password_hash(password))
            db.session.add(user)
            db.session.commit()
            flash("You have now registered successfully.")
            return redirect(url_for("auth.login")) # send the user to the login page

    return render_template("register.html") # show the form

@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        user = User.query.filter_by(email=email).first() # This is done to try finmd the account

        # The account now must exist and the password must match the hash
        if user and check_password_hash(user.password_hash, request.form["password"]):
            login_user(user) 
            flash("You are now logged in.")
            return redirect(url_for("home"))
        flash("Incorrect email or password.")

    return render_template("login.html")

@auth.route("/logout", methods=["POST"])
#Only the logged in users are allowed to log out
@login_required
# Need to end the users session
def logout():
    logout_user()
    flash("You have logged out.")
    return redirect(url_for("auth.login"))

