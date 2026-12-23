import os

from flask import Flask

from .config import config_by_name
from .extensions import db, migrate
from .health import health_bp


def create_app(config_name=None):
    app = Flask(__name__)
    selected_config = config_name or os.environ.get("APP_ENV") or "development"
    app.config.from_object(config_by_name[selected_config.lower()])
    missing_settings = [
        setting
        for setting in ("JWT_SECRET", "DATABASE_URL")
        if not app.config.get(setting) or not str(app.config[setting]).strip()
    ]
    if missing_settings:
        raise RuntimeError(
            f"Missing required configuration: {', '.join(missing_settings)}"
        )

    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(health_bp)
    return app
