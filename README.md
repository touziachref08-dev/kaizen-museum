# Kaizen Museum

Musée des réussites de l'Humanité (2006-2046), salles Sécurité, Qualité, Kaizen.
Architecture MVC avec Flask, présentation Jinja/CSS et persistance SQLite.

    backend/app/models        Modèle : Salle, Invention
    backend/app/repositories  Accès au catalogue SQLite
    backend/app/services      Règles métier
    backend/app/controllers   Routes (Contrôleur)
    frontend/templates       Pages Jinja (Vue)
    frontend/static          Thème et design
    database/schema.sql      Schéma SQLite
    database/museum.sqlite3  Base locale générée au premier lancement
    tests                    Tests pytest

Le catalogue est initialisé dans `database/museum.sqlite3` au premier lancement.
La base générée est locale et ignorée par Git. La recherche permet de filtrer par salle et par année.

## 1. Lancer en local (Python 3.11 ou plus)

Windows (PowerShell) :

    py -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt pytest pytest-cov
    .venv\Scripts\python -m pytest --cov=backend.app
    .venv\Scripts\python run.py

Linux / macOS :

    python3 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt pytest pytest-cov
    .venv/bin/python -m pytest --cov=backend.app
    .venv/bin/python run.py

Ouvrir http://127.0.0.1:5000

## 2. GitHub, CI et SonarCloud

Le dossier ZIP ne contient pas l'historique Git. Créer un dépôt GitHub public vide, puis
initialiser et pousser le projet depuis ce dossier :

    git init -b main
    git add .
    git commit -m "Initial project import"
    git remote add origin https://github.com/OWNER/REPOSITORY.git
    git push -u origin main

Remplacer `OWNER/REPOSITORY` par le chemin réel du dépôt.

Le workflow `.github/workflows/ci.yml` lance les tests avec `pytest-cov` et produit
`coverage.xml`. JaCoCo ne s'applique pas à cette application Python.
Le workflow Toyota généré à l'inscription exécute le contrôle de conformité, les tests,
l'analyse SonarCloud et les autres contrôles du défi.

1. Enregistrer le token SonarCloud comme secret `SONAR_TOKEN` dans GitHub > Settings >
   Secrets and variables > Actions. Ne jamais le mettre dans le code.
2. Copier le fichier d'appel personnalisé émis par le bot dans `.github/workflows/` sans
   le modifier : son empreinte est vérifiée à chaque exécution.
3. Pousser sur `main` et vérifier les contrôles des deux workflows dans l'onglet Actions.
4. Après un premier passage réussi, protéger `main` dans GitHub et exiger les contrôles
   réussis du CI et du workflow Toyota. Créer les futures modifications par branche et Pull Request.

## 3. Historique Git

Les commits doivent décrire des changements réellement effectués et vérifiables. Ne pas
reconstituer artificiellement l'historique du projet en découpant les fichiers existants ou
en antidatant des commits. Pour les évolutions futures, faire des commits cohérents (par
exemple une fonctionnalité, un correctif ou des tests liés) et lancer les tests avant de pousser.
