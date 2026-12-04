"""Application Kaizen Museum (MVC)."""

import secrets

from flask import Flask, render_template
from flask_wtf import CSRFProtect

from app.controllers.museum_controller import creer_blueprint
from app.repositories.invention_repository import InventionRepository
from app.services.museum_service import MuseumService

ENTETES = {
    "Content-Security-Policy": "default-src 'self'; frame-ancestors 'none'",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
}


def create_app():
    """Fabrique de l'application."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = secrets.token_hex(32)
    CSRFProtect(app)
    app.register_blueprint(creer_blueprint(MuseumService(InventionRepository())))

    @app.after_request
    def securiser(reponse):
        reponse.headers.update(ENTETES)
        return reponse

    @app.errorhandler(404)
    def introuvable(_erreur):
        return render_template("404.html"), 404

    return app
