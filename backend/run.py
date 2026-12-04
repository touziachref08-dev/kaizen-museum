"""Point d'entrée local."""

from .app import create_app


def main():
    """Lance le serveur de développement Flask."""
    create_app().run(host="127.0.0.1", port=5000)


if __name__ == "__main__":
    main()
