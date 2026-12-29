"""This fills in the database with made up demo data"""

from werkzeug.security import generate_password_hash

from app import app
from models import Category, Ticket, User, db

DEMO_PASSWORD = "Password123" # this is the made up password only for the demo accounts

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
    ("Other", "Anything else"),
]

# (name, email, role)
USERS = [
    ("Admin User", "admin@example.com", "admin"),
    ("Test User", "test@example.com", "regular"),
    ("Tim Shawn", "tim@example.com", "regular"),
    ("Sam Phinly", "sam@example.com", "regular"),
    ("Mo Khan", "mo@example.com", "regular"),
    ("Alex Blu", "alex@example.com", "regular"),
    ("Dan Cooper", "dan@example.com", "regular"),
    ("David Kiran", "david@example.com", "regular"),
    ("Raman Mila", "raman@example.com", "regular"),
    ("Kayden Pantheras", "kayden@example.com", "regular"),
]

# (title, description, priority, status, category, user email)
TICKETS = [
    ("Laptop will not start", "the screen stays black.", "High", "Open", "Hardware", "test@example.com"),
    ("Install design software", "Needed for a new project.", "Low", "Open", "Software", "tim@example.com"),
    ("Wi-Fi keeps disconnecting", "Disconnects every hour", "Medium", "In Progress", "Network", "sam@example.com"),
    ("Cannot send emails", "Messages stay in the outbox without sending", "High", "In Progress", "Email", "mo@example.com"),
    ("Account is locked", "I entered the wrong password too many times", "High", "Resolved", "Passwords", "alex@example.com"),
    ("Printer not scanning", "The printer will not scan any documents", "Low", "Resolved", "Printing", "dan@example.com"),
    ("Need more folder access", "I cannot open my teams folder and files", "Medium", "Open", "Access", "david@example.com"),
    ("Desk phone will not pick up calls", "The phone rings but I cannot pick it up", "Medium", "In Progress", "phones", "raman@example.com"),
    ("Suspicious emails", "Received an email with a link asking for login details", "High", "Resolved", "Security", "kayden@example.com"),
    ("Enroll apprentice", "Apprentice requires equipment for when they start", "Medium", "Open", "Other", "test@example.com"),
]

# add any catgeory that are missing
def add_categories():
    for name, description in CATEGORIES:
        if not Category.query.filter_by(name=name).first():
            db.session.add(Category(name=name, description=description))
    db.session.commit()

# add any demo users that are missing
def add_users():
    for name, email, role in USERS:
        if not User.query.filter_by(email=email).first():
            db.session.add(User(name=name, email=email, role=role, password_hash=generate_password_hash(DEMO_PASSWORD)))
    db.session.commit()

# add any demo tickets that are missing
def add_tickets():
    for title, description, priority, status, category_name, email in TICKETS:
        if not Ticket.query.filter_by(title=title).first():
            db.session.add(Ticket(title=title, description=description, priority=priority, status=status, category=Category.query.filter_by(name=category_name).first(),user=User.query.filter_by(email=email).first()))
    db.session.commit()

with app.app_context():
    add_categories()
    add_users()
    add_tickets()
    print("Categories:", Category.query.count())
    print("Users:", User.query.count())
    print("Tickets:", Ticket.query.count())
