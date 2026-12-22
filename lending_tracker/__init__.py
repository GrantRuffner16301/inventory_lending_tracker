from flask import Flask

from .extensions import db, migrate
from .health import health_bp


def create_app(config_name=None):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///dev.db"
    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(health_bp)
    return app
