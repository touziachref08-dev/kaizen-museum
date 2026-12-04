"""Accès SQLite aux salles et aux inventions du musée."""

import sqlite3
from contextlib import contextmanager
from pathlib import Path

from app.models.invention import Invention, Salle

SALLES = (
    Salle("securite", "Sécurité", "Protéger les personnes avant que l'accident arrive."),
    Salle("qualite", "Qualité", "Faire bien du premier coup, et le prouver."),
    Salle("kaizen", "Kaizen", "Progresser un peu, tous les jours, ensemble."),
)

INVENTIONS = (
    Invention(
        "github", "GitHub", 2008, "kaizen",
        "Une plateforme pour héberger et relire du code à plusieurs.",
        "Chaque changement devient visible, discuté et réversible.",
    ),
    Invention(
        "checklist-chirurgie", "Check-list de sécurité au bloc opératoire", 2008, "securite",
        "L'Organisation mondiale de la santé propose une liste de contrôles avant, "
        "pendant et après l'opération.",
        "Un geste simple qui aide les équipes à éviter des erreurs graves.",
    ),
    Invention(
        "docker", "Docker", 2013, "kaizen",
        "Des conteneurs pour exécuter une application de la même façon partout.",
        "Les écarts entre le poste de développement et le serveur diminuent.",
    ),
    Invention(
        "iso-9001", "ISO 9001, version 2015", 2015, "qualite",
        "La norme de management de la qualité met l'accent sur l'approche par les risques.",
        "Les organisations anticipent les défauts au lieu de seulement les corriger.",
    ),
    Invention(
        "iso-45001", "ISO 45001", 2018, "securite",
        "Une norme internationale pour le management de la santé et de la sécurité au travail.",
        "Un cadre commun pour prévenir les blessures et les maladies professionnelles.",
    ),
    Invention(
        "ecall", "Appel d'urgence automatique eCall", 2018, "securite",
        "L'Union européenne l'impose aux nouveaux modèles de voitures particulières.",
        "Les secours peuvent être alertés même si les occupants ne peuvent pas parler.",
    ),
    Invention(
        "andon-vocal", "L'andon qui écoute", 2029, "kaizen",
        "Un assistant d'atelier recueille chaque idée d'amélioration à voix haute.",
        "Aucune bonne idée ne se perd entre deux équipes.", True,
    ),
    Invention(
        "jumeau-qualite", "Le jumeau qualité", 2034, "qualite",
        "Chaque produit possède un double numérique qui signale un défaut avant sa fabrication.",
        "Les rebuts deviennent l'exception.", True,
    ),
    Invention(
        "bouclier-pieton", "Le carrefour protecteur", 2041, "securite",
        "Véhicules et rues coordonnent leurs mouvements autour des piétons.",
        "La ville vise enfin zéro collision.", True,
    ),
    Invention(
        "atelier-apprenant", "L'atelier apprenant", 2046, "kaizen",
        "Les savoir-faire se transmettent d'une génération à l'autre par simulation partagée.",
        "L'humain reste au centre et chacun peut enseigner.", True,
    ),
)


class InventionRepository:
    """Initialise le catalogue et fournit des lectures depuis SQLite."""

    def __init__(self, inventions=INVENTIONS, salles=SALLES, database_path=None):
        default_path = Path(__file__).resolve().parents[2] / "instance" / "museum.sqlite3"
        self._database_path = Path(database_path or default_path)
        self._inventions = tuple(inventions)
        self._salles = tuple(salles)
        self._initialiser()

    @contextmanager
    def _connexion(self):
        self._database_path.parent.mkdir(parents=True, exist_ok=True)
        connexion = sqlite3.connect(self._database_path)
        connexion.row_factory = sqlite3.Row
        connexion.execute("PRAGMA foreign_keys = ON")
        try:
            yield connexion
            connexion.commit()
        except Exception:
            connexion.rollback()
            raise
        finally:
            connexion.close()

    def _initialiser(self):
        with self._connexion() as connexion:
            connexion.executescript(
                """
                CREATE TABLE IF NOT EXISTS salles (
                    code TEXT PRIMARY KEY,
                    nom TEXT NOT NULL,
                    description TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS inventions (
                    code TEXT PRIMARY KEY,
                    titre TEXT NOT NULL,
                    annee INTEGER NOT NULL CHECK (annee BETWEEN 2006 AND 2046),
                    salle TEXT NOT NULL REFERENCES salles(code),
                    resume TEXT NOT NULL,
                    impact TEXT NOT NULL,
                    fiction INTEGER NOT NULL CHECK (fiction IN (0, 1))
                );
                """
            )
            connexion.executemany(
                "INSERT OR IGNORE INTO salles (code, nom, description) VALUES (?, ?, ?)",
                ((s.code, s.nom, s.description) for s in self._salles),
            )
            connexion.executemany(
                """
                INSERT OR IGNORE INTO inventions
                    (code, titre, annee, salle, resume, impact, fiction)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    (
                        i.code,
                        i.titre,
                        i.annee,
                        i.salle,
                        i.resume,
                        i.impact,
                        int(i.fiction),
                    )
                    for i in self._inventions
                ),
            )

    def inventions(self):
        with self._connexion() as connexion:
            lignes = connexion.execute(
                "SELECT code, titre, annee, salle, resume, impact, fiction "
                "FROM inventions ORDER BY annee, titre"
            ).fetchall()
        return tuple(
            Invention(
                ligne["code"],
                ligne["titre"],
                ligne["annee"],
                ligne["salle"],
                ligne["resume"],
                ligne["impact"],
                bool(ligne["fiction"]),
            )
            for ligne in lignes
        )

    def salles(self):
        with self._connexion() as connexion:
            lignes = connexion.execute(
                """
                SELECT code, nom, description FROM salles
                ORDER BY CASE code
                    WHEN 'securite' THEN 0
                    WHEN 'qualite' THEN 1
                    WHEN 'kaizen' THEN 2
                    ELSE 3
                END, code
                """
            ).fetchall()
        return tuple(
            Salle(ligne["code"], ligne["nom"], ligne["description"])
            for ligne in lignes
        )
