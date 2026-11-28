import os
import secrets

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect, generate_csrf
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()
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
    migrate.init_app(app, db)
    csrf.init_app(app)

    # Make the token helper available to every Jinja template.
    @app.context_processor
    def inject_csrf_token():
        return {"csrf_token": generate_csrf}

    # Tests use an isolated database. Production schema changes are managed
    # exclusively through Flask-Migrate (flask db upgrade).
    if app.config.get("TESTING"):
        with app.app_context():
            db.create_all()

    from app.routes import init_routes
    init_routes(app)

    return app
