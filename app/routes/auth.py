from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from app.models import db, User, UserRole
from app.utils.security import hash_password, check_password

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")

        existing_user = User.query.filter(
            (User.username == username) |
            (User.email == email)
        ).first()

        if existing_user:
            flash("Użytkownik już istnieje")
            return redirect(url_for("auth.register"))

        user = User(
            username=username,
            email=email,
            password_hash=hash_password(password),
            role=UserRole.USER
        )

        db.session.add(user)
        db.session.commit()

        flash("Konto utworzone")
        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()

        if not user:
            flash("Nieprawidłowe dane")
            return redirect(url_for("auth.login"))

        if not check_password(password, user.password_hash):
            flash("Nieprawidłowe dane")
            return redirect(url_for("auth.login"))

        login_user(user)

        flash("Zalogowano")
        return redirect(url_for("dashboard"))

    return render_template("login.html")


@auth_bp.route("/logout")
@login_required
def logout():

    logout_user()

    flash("Wylogowano")
    return redirect(url_for("home"))