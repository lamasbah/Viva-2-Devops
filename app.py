
import os
from functools import wraps

import click
from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, abort
)
from flask_login import (
    LoginManager, UserMixin, login_user,
    logout_user, login_required, current_user
)
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "development-key-change-before-deployment"
)

basedir = os.path.abspath(os.path.dirname(__file__))
app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///" + os.path.join(basedir, "support.db")
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


# DATABASE MODELS

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="customer")

    tickets = db.relationship("Ticket", backref="owner", lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    message = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default="Open")
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# ROLE PERMISSION DECORATOR

def role_required(*roles):
    def decorator(function):
        @wraps(function)
        @login_required
        def wrapper(*args, **kwargs):
            if current_user.role not in roles:
                abort(403)
            return function(*args, **kwargs)
        return wrapper
    return decorator


# LOGIN AND REGISTRATION

@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("home"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or not password:
            return render_template(
                "register.html", error="Please complete all fields."
            )

        if len(password) < 8:
            return render_template(
                "register.html",
                error="Password must be at least 8 characters."
            )

        if User.query.filter_by(email=email).first():
            return render_template(
                "register.html", error="An account already exists."
            )

        user = User(name=name, email=email, role="customer")
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        flash("Account created. Please log in.")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("home"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("home"))

        return render_template(
            "login.html", error="Invalid email or password."
        )

    return render_template("login.html")


@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))


# CUSTOMER AND SUPPORT DASHBOARD

@app.route("/")
@login_required
def home():
    search_query = request.args.get("search", "").strip().lower()

    if current_user.role == "customer":
        query = Ticket.query.filter_by(user_id=current_user.id)
    else:
        query = Ticket.query

    if search_query:
        query = query.filter(
            db.or_(
                db.cast(Ticket.id, db.String).ilike(f"%{search_query}%"),
                Ticket.name.ilike(f"%{search_query}%"),
                Ticket.email.ilike(f"%{search_query}%")
            )
        )

    displayed_tickets = query.order_by(Ticket.id.desc()).all()

    return render_template(
        "index.html",
        tickets=displayed_tickets,
        search_query=request.args.get("search", ""),
        error=None
    )


@app.route("/submit", methods=["POST"])
@login_required
def submit_ticket():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        flash("Please complete all fields.")
        return redirect(url_for("home"))

    ticket = Ticket(
        name=name,
        email=email,
        message=message,
        status="Open",
        user_id=current_user.id
    )

    db.session.add(ticket)
    db.session.commit()

    flash("Support ticket submitted successfully.")
    return redirect(url_for("home"))


@app.route("/resolve/<int:ticket_id>", methods=["POST"])
@role_required("agent", "admin")
def resolve_ticket(ticket_id):
    ticket = db.session.get(Ticket, ticket_id)

    if ticket is None:
        abort(404)

    ticket.status = "Resolved"
    db.session.commit()

    flash("Ticket marked as resolved.")
    return redirect(url_for("home"))


# ADMIN USER MANAGEMENT

@app.route("/admin", methods=["GET", "POST"])
@role_required("admin")
def admin():
    if request.method == "POST":
        user_id = request.form.get("user_id", type=int)
        new_role = request.form.get("role", "")

        if new_role not in ("customer", "agent", "admin"):
            abort(400)

        user = db.session.get(User, user_id)

        if user is None:
            abort(404)

        if user.id == current_user.id and new_role != "admin":
            flash("You cannot remove your own administrator role.")
            return redirect(url_for("admin"))

        user.role = new_role
        db.session.commit()

        flash("User role updated successfully.")
        return redirect(url_for("admin"))

    users = User.query.order_by(User.id).all()
    return render_template("admin.html", users=users)


@app.route("/health")
def health():
    return {"status": "healthy", "version": "v2"}, 200


# CREATE DATABASE AND ADMIN ACCOUNT

@app.cli.command("create-admin")
def create_admin():
    """Create the first administrator account securely."""

    email = click.prompt("Administrator email").strip().lower()

    if User.query.filter_by(email=email).first():
        click.echo("An account with this email already exists.")
        return

    name = click.prompt("Administrator name")
    password = click.prompt(
        "Administrator password", hide_input=True,
        confirmation_prompt=True
    )

    if len(password) < 8:
        click.echo("Password must be at least 8 characters.")
        return

    admin_user = User(
        name=name,
        email=email,
        role="admin"
    )
    admin_user.set_password(password)

    db.session.add(admin_user)
    db.session.commit()

    click.echo("Administrator account created successfully.")


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=15000, debug=False)

