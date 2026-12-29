"""This is the main file that will set up and run the help desk app"""

import os
import logging
from flask import Flask, flash, redirect, render_template, request, url_for
from flask_login import LoginManager, login_required
from flask_wtf.csrf import CSRFError, CSRFProtect

from auth import auth
from models import User, db

from tickets import tickets

from categories import categories

from users import users

#write messages to app.log and to teh terminal 
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s: %(message)s",
    handlers=[logging.FileHandler("app.log"), logging.StreamHandler()],
)

# need to create the app
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///helpdesk.db" # The databse file
# The real key is set on Render; the fallback is only for my laptop
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-key")
db.init_app(app) # link the database to the app
CSRFProtect(app) # this will help protect forms from fake submissions
app.register_blueprint(auth)
app.register_blueprint(tickets) # this is to add the ticket pages
app.register_blueprint(categories) # this adds the category pages
app.register_blueprint(users) # add the user pages

login_manager = LoginManager(app)
login_manager.login_view = "auth.login"



@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))

with app.app_context():
    db.create_all()

# the home page
@app.route("/")
# visitors must be logged in to see the home page 
@login_required
def home():
    return render_template("home.html")

@app.errorhandler(CSRFError)
def handle_csrf_error(error):
    app.logger.warning("CSRF eerror on %s: %s, request.path, error.description")
    flash("Your page expired. Please try again.")
    return redirect(url_for("home"))

@app.errorhandler(403)
@app.errorhandler(404)
@app.errorhandler(500)
def handle_error(error):
    db.session.rollback()
    app.logger.warning("% on %", error.name, request.path)
    return render_template("error.html", error=error), error.code

if __name__ == "__main__":
    app.run(debug=True)
