"""Application Kaizen Museum (MVC)."""

import secrets
from pathlib import Path

from flask import Flask, render_template
from flask_wtf import CSRFProtect

from .controllers.museum_controller import creer_blueprint
from .repositories.invention_repository import InventionRepository
from .services.museum_service import MuseumService

ENTETES = {
    "Content-Security-Policy": "default-src 'self'; frame-ancestors 'none'",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
}
PROJECT_ROOT = Path(__file__).resolve().parents[2]
FRONTEND_ROOT = PROJECT_ROOT / "frontend"


def create_app(test_config=None):
    """Fabrique de l'application."""
    app = Flask(
        __name__,
        template_folder=str(FRONTEND_ROOT / "templates"),
        static_folder=str(FRONTEND_ROOT / "static"),
        static_url_path="/static",
    )
    app.config.from_mapping(
        SECRET_KEY=secrets.token_hex(32),
        DATABASE=str(PROJECT_ROOT / "database" / "museum.sqlite3"),
    )
    if test_config is not None:
        app.config.update(test_config)
    CSRFProtect(app)
    repository = InventionRepository(database_path=app.config["DATABASE"])
    app.register_blueprint(creer_blueprint(MuseumService(repository)))

    @app.after_request
    def securiser(reponse):
        reponse.headers.update(ENTETES)
        return reponse

    @app.errorhandler(404)
    def introuvable(_erreur):
        return render_template("404.html"), 404

    return app
