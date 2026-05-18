from flask import Flask, render_template
from .models import db
from flask_migrate import Migrate
from flask_login import LoginManager
from .routes.auth import auth_bp
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = "login"
from flask_login import login_required, current_user
from .routes.photos import photos_bp



def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(auth_bp)

    @app.route("/")
    def home():
        return render_template("index.html")

    @app.route("/login")
    def login_page():
        return render_template("login.html")

    @app.route("/register")
    def register_page():
        return render_template("register.html")

    @app.route("/gallery")
    def gallery():
        return render_template("gallery.html")

    login_manager.init_app(app)
    from .models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    @app.route("/dashboard")
    @login_required
    def dashboard():
        return render_template("dashboard.html", user=current_user)

    app.register_blueprint(photos_bp)

    return app