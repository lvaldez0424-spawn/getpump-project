import os
from flask import Flask
from .config import config_by_name


def create_app(config_name=None):
    app = Flask(__name__)

    # Pick config from passed argument, or APP_CONFIG env var, or default to 'development'
    env_name = config_name or os.getenv("APP_CONFIG", "development")
    app.config.from_object(config_by_name[env_name])
    app.config["CONFIG_NAME"] = env_name

    # Import and initialize extensions
    from .extensions import db, migrate
    db.init_app(app)
    migrate.init_app(app, db)

    # Import and register blueprint
    from .routes import main_bp
    app.register_blueprint(main_bp)

    return app
