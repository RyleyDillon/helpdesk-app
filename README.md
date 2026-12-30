# helpdesk-app

A web app or raising and managing IT help desk tickets, built with Python, Flask and SQLite.

**Live app:** https://helpdesk-app-e8yz.onrender.com
The free hosting sleeps when unused, so the first page may be slow to load. Live data will reset when the app restarts.

## Features
- Register, log in and log out
- Two roles: admin and regular user
- Tickets, categories and users stored in linked tables
- Admins can create, view, edit and delete
- Regular users can create, view and edit, but not delete
- Validation, success and error messages, and confirmation before deleting or logging out

## Running it on your computer
You need Python 3.13 Run these in the project folder:

'''
python -m pip install -r requirements.txt
python seed.py
python app.py
'''

Then open http://127.0.0.1:5000

'seed.py' adds the sample data.

## Demo accounts
These are made-up accounts for testing  only.

| Role | Email | Password |
|---|---|---|
| Admin | admin@example.com | Password123 |
| Regular | test@example.com | Password123 |