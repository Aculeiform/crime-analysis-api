from flask import Flask, jsonify
from config import config_map
from crime_api.extensions import db, migrate


def create_app(config_name: str = "development"):
    app = Flask(__name__)
    app.config.from_object(config_map[config_name])

    db.init_app(app)
    migrate.init_app(app, db)

    from crime_api import models
    from crime_api.incidents import incidents_bp
    app.register_blueprint(incidents_bp)

    @app.get("/")
    def index():
        return jsonify({"status": "running"})

    return app