from flask_wtf.csrf import CSRFProtect

from auth import auth

from flask import Flask

from models import db

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///helpdesk.db" # this is the database file
db.init_app(app) # this will link the database to the app

app.config["SECRET_KEY"] = "dev-only-key" # we'll secure this before deploying
CSRFProtect(app) # protects forms from fake submissions
app.register_blueprint(auth)

with app.app_context():
    db.create_all() # this will create the tables in the database if they don't exist

@app.route("/")
def home():
    return "Help Desk is running"

if __name__ == "__main__":
    app.run(debug=True)