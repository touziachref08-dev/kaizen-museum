"""Collection en mémoire, sans base de données."""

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
    """Lecture seule des salles et des inventions."""

    def __init__(self, inventions=INVENTIONS, salles=SALLES):
        self._inventions = tuple(inventions)
        self._salles = tuple(salles)

    def inventions(self):
        return self._inventions

    def salles(self):
        return self._salles
