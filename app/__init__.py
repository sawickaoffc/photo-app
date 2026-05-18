from flask import Flask, render_template
from flask_migrate import Migrate
from flask_login import LoginManager, login_required, current_user

from .models import db, User

migrate = Migrate()

login_manager = LoginManager()
login_manager.login_view = "auth.login"


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def create_app():

    app = Flask(__name__)

    app.config.from_object("config.Config")

    db.init_app(app)

    migrate.init_app(app, db)

    # WAŻNE
    login_manager.init_app(app)

    # blueprinty
    from .routes.auth import auth_bp
    from .routes.photos import photos_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(photos_bp)

    @app.route("/")
    def home():
        return render_template("index.html")

    @app.route("/dashboard")
    @login_required
    def dashboard():
        return render_template(
            "dashboard.html",
            user=current_user
        )

    return app