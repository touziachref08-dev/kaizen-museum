from contextlib import closing
import sqlite3

import pytest

from backend.app.models.invention import Invention
from backend.app.repositories.invention_repository import InventionRepository
from backend.app.services.museum_service import MuseumService


@pytest.fixture
def service(tmp_path):
    return MuseumService(
        InventionRepository(database_path=tmp_path / "museum.sqlite3")
    )


def test_frise_triee_par_annee(service):
    annees = [i.annee for i in service.rechercher()]
    assert annees == sorted(annees)


def test_recherche_sans_accent_ni_casse(service):
    assert [i.code for i in service.rechercher("OPERATOIRE")] == ["checklist-chirurgie"]


def test_filtre_par_salle(service):
    assert {i.salle for i in service.rechercher(salle="qualite")} == {"qualite"}


def test_filtre_par_annee(service):
    assert [i.code for i in service.rechercher(annee=2013)] == ["docker"]


def test_annees_disponibles(service):
    annees = service.annees()
    assert annees == tuple(sorted(set(annees)))
    assert 2013 in annees


def test_elements_inconnus(service):
    assert service.salle("x") is None
    assert service.invention("x") is None
    assert service.voisines("x") == (None, None)


def test_voisines_aux_extremites(service):
    parcours = service.rechercher()
    assert service.voisines(parcours[0].code) == (None, parcours[1])
    assert service.voisines(parcours[-1].code) == (parcours[-2], None)


def test_statistiques_et_fictions_dans_le_futur(service):
    stats = service.statistiques()
    assert stats["total"] == stats["reelles"] + stats["fictions"]
    assert all(i.fiction == (i.annee > 2026) for i in service.rechercher())


def test_catalogue_persiste_dans_sqlite(tmp_path):
    database_path = tmp_path / "museum.sqlite3"
    InventionRepository(database_path=database_path)

    with closing(sqlite3.connect(database_path)) as connexion:
        with connexion:
            connexion.execute(
                "UPDATE inventions SET titre = ? WHERE code = ?",
                ("Docker modifié", "docker"),
            )

    repository = InventionRepository(database_path=database_path)
    docker = next(i for i in repository.inventions() if i.code == "docker")
    assert docker.titre == "Docker modifié"


def test_invention_sans_salle_est_rejetee(tmp_path):
    invention = Invention(
        "inconnue", "Invention inconnue", 2020, "salle-absente", "Résumé", "Impact"
    )
    with pytest.raises(sqlite3.IntegrityError):
        InventionRepository(
            inventions=(invention,), database_path=tmp_path / "museum.sqlite3"
        )
