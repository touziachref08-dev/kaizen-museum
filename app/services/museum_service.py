"""Recherche, filtres et visite guidée."""

import unicodedata


def _normaliser(texte):
    decompose = unicodedata.normalize("NFD", texte.lower())
    return "".join(c for c in decompose if unicodedata.category(c) != "Mn")


class MuseumService:
    """Logique métier, indépendante du web."""

    def __init__(self, repository):
        self._repository = repository

    def salles(self):
        return self._repository.salles()

    def salle(self, code):
        return next((s for s in self.salles() if s.code == code), None)

    def annees(self):
        return tuple(sorted({i.annee for i in self._repository.inventions()}))

    def rechercher(self, texte="", salle="", annee=None):
        cible = _normaliser(texte.strip())
        resultats = [
            i for i in self._repository.inventions()
            if (not salle or i.salle == salle)
            and (annee is None or i.annee == annee)
            and cible in _normaliser(f"{i.titre} {i.resume} {i.annee}")
        ]
        return sorted(resultats, key=lambda i: (i.annee, i.titre))

    def invention(self, code):
        return next((i for i in self.rechercher() if i.code == code), None)

    def voisines(self, code):
        """Retourne les inventions précédente et suivante dans le temps."""
        parcours = self.rechercher()
        codes = [i.code for i in parcours]
        if code not in codes:
            return None, None
        rang = codes.index(code)
        precedente = parcours[rang - 1] if rang > 0 else None
        suivante = parcours[rang + 1] if rang + 1 < len(parcours) else None
        return precedente, suivante

    def statistiques(self):
        tout = self.rechercher()
        fictions = sum(1 for i in tout if i.fiction)
        return {"total": len(tout), "reelles": len(tout) - fictions, "fictions": fictions}
