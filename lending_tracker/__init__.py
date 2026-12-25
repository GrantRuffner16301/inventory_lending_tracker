from flask import Flask
from .config import config_by_name
from .extensions import db, migrate
from .health import health_bp
from .loan_app.loan_app import loan_app_dp
from .user_app.auth_app import user_app_dp

def create_app(config_name="development"):
    app = Flask(__name__)
    config_class = config_by_name.get(config_name)
    
    if config_class is None:
        raise ValueError(
            f"unknown configuration: {config_name}."
            f"Choose from: {', '.join(config_by_name)}"
        )

    app.config.from_object(config_class)
    app.config["CONFIG_CLASS_NAME"] = config_class.__name__
    db.init_app(app)
    migrate.init_app(app, db)
    from .user_app.model import User  # noqa: F401
    
    app.register_blueprint(health_bp)
    app.register_blueprint(user_app_dp)
    app.register_blueprint(loan_app_dp)
    
    return app
