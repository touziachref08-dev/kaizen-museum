# Kaizen Museum

Musée des réussites de l'Humanité (2006-2046), salles Sécurité, Qualité, Kaizen.
Architecture MVC avec Flask.

    app/models        Modèle : Salle, Invention
    app/repositories  Données en mémoire
    app/services      Règles métier
    app/controllers   Routes (Contrôleur)
    app/templates     Pages (Vue)
    app/static        Thème et design
    tests             Tests pytest

## 1. Lancer en local (Python 3.10 ou plus)

Windows (PowerShell) :

    py -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt pytest pytest-cov
    .venv\Scripts\python -m pytest --cov
    .venv\Scripts\python run.py

Linux / macOS :

    python3 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt pytest pytest-cov
    .venv/bin/python -m pytest --cov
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

Le workflow `.github/workflows/ci.yml` lance les tests, produit `coverage.xml` et envoie
la couverture à SonarCloud. Pour l'activer :

1. Importer le dépôt GitHub dans SonarCloud et désactiver l'analyse automatique.
2. Créer un token SonarCloud et l'enregistrer dans GitHub > Settings > Secrets and variables
   > Actions > Secrets sous le nom `SONAR_TOKEN`. Ne jamais le mettre dans le code.
3. Ajouter les variables Actions `SONAR_ORGANIZATION` et `SONAR_PROJECT_KEY`, avec les
   clés exactes affichées dans la configuration du projet SonarCloud.
4. Copier le fichier d'inscription Toyota généré dans `.github/workflows/` sans le modifier.
   Ce fichier doit être obtenu auprès du service d'inscription ; il n'est pas inclus dans le ZIP.
5. Pousser sur `main` et vérifier que le workflow `quality-gate` réussit dans l'onglet Actions.
6. Après un premier passage réussi, protéger `main` dans GitHub et exiger le contrôle `quality-gate`.
   Créer les futures modifications par branche et Pull Request.

## 3. Historique Git

Les commits doivent décrire des changements réellement effectués et vérifiables. Ne pas
reconstituer artificiellement l'historique du projet en découpant les fichiers existants ou
en antidatant des commits. Pour les évolutions futures, faire des commits cohérents (par
exemple une fonctionnalité, un correctif ou des tests liés) et lancer les tests avant de pousser.
