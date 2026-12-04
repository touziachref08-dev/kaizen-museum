"""Modèles métier du musée."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Salle:
    """Salle thématique du musée."""

    code: str
    nom: str
    description: str


@dataclass(frozen=True)
class Invention:
    """Réussite exposée dans le musée."""

    code: str
    titre: str
    annee: int
    salle: str
    resume: str
    impact: str
    fiction: bool = False
