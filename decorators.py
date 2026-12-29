"""Reusable access checks."""

from functools import wraps
from flask import abort
from flask_login import current_user

# This is to only allow admin users to open the page
def admin_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        if current_user.role != "admin":
            abort(403) # This means that its not allowed
        return view(*args, **kwargs)
    return wrapper
