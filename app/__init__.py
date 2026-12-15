import os
from pathlib import Path
from flask import Flask
from config import Config
from app.extensions import db, login_manager, csrf, migrate


def create_app():
    app = Flask(
        __name__,
        instance_path="/tmp/instance" if os.getenv("VERCEL") else None
    )
    app.config.from_object(Config)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    migrate.init_app(app, db)

    from app import models
    from app.routes import main
    app.register_blueprint(main)

    return app
