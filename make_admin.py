"""Turns an existing user into an admin"""

from app import app
from models import User, db

email = input("Email of the user: ").strip().lower()

with app.app_context():
    user = User.query.filter_by(email=email).first()
    if user:
        user.role = "admin"
        db.session.commit()
        print(user.name, "is now an admin")
    else:
        print("No user found with that email.")