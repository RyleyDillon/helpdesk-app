"""Pages for working with ticket categories"""

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required

from decorators import admin_required
from models import Category, db

categories = Blueprint("categories", __name__)

# return an error message, or none if the details are valid
def validate_category(name, description, category):
    if not name or len(name) > 50:
        return "Enter a name of up to 50 characters"
    if not description or len(description) > 255:
        return "Enter a description of up to 255 characters"
    # Look for another category with same name, ignoring capitals 
    match = Category.query.filter(db.func.lower(Category.name) == name.lower()).first()
    if match and match.id != category.id:
        return "A category with that name already exists."
    return None

# Show the form, and save it when submitted. Used for adding and editing
def save_category(category):
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()
        error = validate_category(name, description, category)
        if error:
            flash(error)
        else:
            category.name = name
            category.description = description
            category.is_active = "is_active" in request.form 
            db.session.add(category)
            db.session.commit()
            flash("Category saved successfully")
            return redirect(url_for("categories.list_categories"))
    return render_template("category_form.html", category=category)

@categories.route("/categories")
@login_required
# show all categories
def list_categories():
    all_categories = Category.query.order_by(Category.name).all()
    return render_template("categories.html", categories=all_categories)

@categories.route("/categories/new", methods=["GET", "POST"])
@login_required
# add a category
def new_category():
    return save_category(Category(name="", description="", is_active=True))

@categories.route("/categories/<int:category_id>/edit", methods=["GET", "POST"])
@login_required
# change a category
def edit_category(category_id):
    return save_category(db.get_or_404(Category, category_id))

@categories.route("/categories/<int:category_id>/delete", methods = ["POST"])
@login_required
@admin_required
# Delete a category unless tickets are using them
def delete_category(category_id):
    category = db.get_or_404(Category, category_id)
    if category.tickets: 
        flash("This category has tickets, so it cannot be deleted.")
    else:
        db.session.delete(category)
        db.session.commit()
        flash("Category deleted successfully.")
    return redirect(url_for("categories.list_categories"))