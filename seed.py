"""Adds sample categories to the database."""

from app import app
from models import Category, db

# Each pair is (name, description)
CATEGORIES = [
    ("Hardware", "Laptops, monitors and other equipment"),
    ("Software", "Installing or fixing applications"),
    ("Network", "Internet and Wi-Fi problems"),
    ("Email", "Sending, receiving and mailbox issues"),
    ("Passwords", "Resets and locked accounts"),
    ("Printing", "Printers and scanners"),
    ("Access", "Permissions for systems and folders"),
    ("phones", "Mobiles and desk phones"),
    ("Security", "Suspicious emails and security concerns"),
    ("Other", "Anything else")
]

with app.app_context():
    for name, description in CATEGORIES:
        if not Category.query.filter_by(name=name).first():
            db.session.add(Category(name=name, description=description))
    db.session.commit()
    print("Categories in database:", Category.query.count())
