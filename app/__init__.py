import os
import secrets

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect, generate_csrf

db = SQLAlchemy()
csrf = CSRFProtect()


def create_app(test_config=None):
    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
        "DATABASE_URL",
        "sqlite:///tasks.db"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Allow tests and alternate deployments to override default settings.
    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    csrf.init_app(app)

    # Make the token helper available to every Jinja template.
    @app.context_processor
    def inject_csrf_token():
        return {"csrf_token": generate_csrf}

    # Register models and create missing tables for a new local installation.
    from app.models import Task

    with app.app_context():
        db.create_all()

    from app.routes import init_routes
    init_routes(app)

    return app
