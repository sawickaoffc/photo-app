from flask import Flask
from .models import db
from flask_migrate import Migrate
from .routes.auth import auth_bp

migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(auth_bp)

    return app