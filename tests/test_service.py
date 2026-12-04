from app.repositories.invention_repository import InventionRepository
from app.services.museum_service import MuseumService

service = MuseumService(InventionRepository())


def test_frise_triee_par_annee():
    annees = [i.annee for i in service.rechercher()]
    assert annees == sorted(annees)


def test_recherche_sans_accent_ni_casse():
    assert [i.code for i in service.rechercher("OPERATOIRE")] == ["checklist-chirurgie"]


def test_filtre_par_salle():
    assert {i.salle for i in service.rechercher(salle="qualite")} == {"qualite"}


def test_elements_inconnus():
    assert service.salle("x") is None
    assert service.invention("x") is None
    assert service.voisines("x") == (None, None)


def test_voisines_aux_extremites():
    parcours = service.rechercher()
    assert service.voisines(parcours[0].code) == (None, parcours[1])
    assert service.voisines(parcours[-1].code) == (parcours[-2], None)


def test_statistiques_et_fictions_dans_le_futur():
    stats = service.statistiques()
    assert stats["total"] == stats["reelles"] + stats["fictions"]
    assert all(i.fiction == (i.annee > 2026) for i in service.rechercher())
