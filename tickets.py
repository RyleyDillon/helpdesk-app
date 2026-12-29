"""Pages for working with help desk tickets."""

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

#This is for the tickets table
from models import Category, Ticket, db

# Admin required view from decorators
from decorators import admin_required

# Groups the ticket pages
tickets = Blueprint("tickets", __name__)
# Te only allowed priorities
PRIORITIES = ["Low", "Medium", "High"]
STATUSES = ["Open", "In Progress", "Resolved"]

#Return an error message, or none if the details are valid
def validate_ticket(title, description, priority, category, current_id=None):
    if not title or len(title) > 100:
        return "Enter a title of up to 100 characters"
    if not description or len(description) > 500:
        return "Enter a description of up to 500 characters"
    if priority not in PRIORITIES:
        return "Choose a valid priority"
    if category is None or (not category.is_active and category.id != current_id):
        return "Choose a valid category"
    return None # This will only return when there are no problems identified

@tickets.route("/tickets")
@login_required # this is required so that only logged in users can view the tickets
# This is to show all of the tickets, specifically newest first
def list_tickets():
    all_tickets = Ticket.query.order_by(Ticket.created_at.desc()).all()
    return render_template("tickets.html", tickets=all_tickets)

@tickets.route("/tickets/new", methods=["GET", "POST"])
@login_required
# THis is for raising a new ticket
def new_ticket():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        priority = request.form.get("priority", "")
        category_id = request.form.get("category_id", 0, type=int)
        category = db.session.get(Category, category_id)

        error = validate_ticket(title, description, priority, category)
        if error:
            flash(error)
        else:
            # This is the current user so whoever is logged in currently
            ticket = Ticket(title=title, description=description, priority=priority, category=category, user=current_user)
            db.session.add(ticket)
            db.session.commit()
            flash("Ticket created successfully")
            return redirect(url_for("tickets.list_tickets"))

    categories = Category.query.filter_by(is_active=True).order_by(Category.name).all()
    return render_template("new_ticket.html", categories=categories, priorities=PRIORITIES)

#The numberin the addresssays which ticket to edit
@tickets.route("/tickets/<int:ticket_id>/edit", methods=["GET", "POST"])
@login_required
#Updating the tickets that already exist
def edit_ticket(ticket_id):
    ticket = db.get_or_404(Ticket, ticket_id) # This will show "not found" if it doesnt exist

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        priority = request.form.get("priority", "")
        status = request.form.get("status", "")
        category_id = request.form.get("category_id", 0, type=int)
        category = db.session.get(Category, category_id)

        #Reuse the same checks as creating the ticket
        error = validate_ticket(title, description, priority, category, ticket.category_id)
        if not error and status not in STATUSES:
            error = "Choose a valid status."

        if error:
            flash(error)
        else:
            ticket.title = title
            ticket.description = description
            ticket.priority = priority
            ticket.status = status
            ticket.category = category
            db.session.commit() # This is to save any changes
            flash("Ticket updated successfully")
            return redirect(url_for("tickets.list_tickets"))
        
    categories = Category.query.filter(db.or_(Category.is_active, Category.id == ticket.category_id)).order_by(Category.name).all()
    return render_template("edit_ticket.html", ticket=ticket, categories=categories, priorities=PRIORITIES, statuses=STATUSES)

@tickets.route("/tickets/<int:ticket_id>/delete", methods=["POST"])
@login_required
@admin_required # this stops regular users from having access
#To delete the ticket
def delete_ticket(ticket_id):
    ticket = db.get_or_404(Ticket, ticket_id)
    db.session.delete(ticket)
    db.session.commit()
    flash("Ticket deleted successfully")
    return redirect(url_for("tickets.list_tickets"))
