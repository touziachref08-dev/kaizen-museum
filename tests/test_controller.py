import pytest

from backend.app import create_app


@pytest.fixture(name="client")
def fixture_client(tmp_path):
    app = create_app(
        {
            "TESTING": True,
            "DATABASE": str(tmp_path / "museum.sqlite3"),
        }
    )
    return app.test_client()


@pytest.mark.parametrize("url", [
    "/", "/frise", "/frise?q=docker&salle=kaizen", "/salles/securite",
    "/inventions/docker", "/inventions/github", "/inventions/atelier-apprenant",
    "/visite", "/health",
])
def test_pages_disponibles(client, url):
    assert client.get(url).status_code == 200


@pytest.mark.parametrize("url", ["/salles/x", "/inventions/x", "/frise?salle=x", "/x"])
def test_pages_introuvables(client, url):
    assert client.get(url).status_code == 404


def test_recherche_sans_resultat(client):
    assert "Aucune réussite" in client.get("/frise?q=zzzz").get_data(as_text=True)


def test_filtre_par_annee(client):
    page = client.get("/frise?annee=2013").get_data(as_text=True)
    assert "Docker" in page
    assert "GitHub" not in page


@pytest.mark.parametrize("annee", ["abc", "2005", "2047"])
def test_annee_invalide(client, annee):
    assert client.get(f"/frise?annee={annee}").status_code == 400


def test_saisie_echappee(client):
    page = client.get("/frise?q=<script>").get_data(as_text=True)
    assert "<script>" not in page


def test_entetes_de_securite(client):
    entetes = client.get("/").headers
    assert entetes["X-Content-Type-Options"] == "nosniff"
    assert "default-src 'self'" in entetes["Content-Security-Policy"]


def test_feuille_de_style_disponible(client):
    assert client.get("/static/css/style.css").status_code == 200
