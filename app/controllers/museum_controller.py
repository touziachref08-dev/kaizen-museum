"""Routes du musée."""

from flask import Blueprint, abort, render_template, request

LONGUEUR_MAX = 60


def creer_blueprint(service):
    """Construit les routes autour du service fourni."""
    pages = Blueprint("museum", __name__)

    @pages.get("/")
    def accueil():
        return render_template(
            "index.html", salles=service.salles(), stats=service.statistiques()
        )

    @pages.get("/frise")
    def frise():
        texte = request.args.get("q", "")[:LONGUEUR_MAX]
        salle = request.args.get("salle", "")
        annee_param = request.args.get("annee", "").strip()
        if annee_param and not annee_param.isdecimal():
            abort(400)
        annee = int(annee_param) if annee_param else None
        if annee is not None and not 2006 <= annee <= 2046:
            abort(400)
        if salle and service.salle(salle) is None:
            abort(404)
        return render_template(
            "frise.html",
            inventions=service.rechercher(texte, salle, annee),
            salles=service.salles(),
            annees=service.annees(),
            texte=texte,
            salle_active=salle,
            annee_active=annee,
        )

    @pages.get("/salles/<code>")
    def salle(code):
        trouvee = service.salle(code)
        if trouvee is None:
            abort(404)
        return render_template(
            "salle.html", salle=trouvee, inventions=service.rechercher(salle=code)
        )

    @pages.get("/inventions/<code>")
    def detail(code):
        invention = service.invention(code)
        if invention is None:
            abort(404)
        precedente, suivante = service.voisines(code)
        return render_template(
            "detail.html",
            invention=invention,
            salle=service.salle(invention.salle),
            precedente=precedente,
            suivante=suivante,
        )

    @pages.get("/visite")
    def visite():
        return render_template("visite.html", depart=service.rechercher()[0])

    @pages.get("/health")
    def sante():
        return {"status": "ok"}

    return pages
