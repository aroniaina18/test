# IHM Backend

Backend Python organise avec une Clean Architecture.

## Structure

```text
src/
  domain/           Règles métier pures: entités, value objects, contrats de repositories
  application/      Cas d'utilisation, DTO, ports applicatifs
  infrastructure/   Implémentations techniques: base de données, sécurité, config, repositories
  interfaces/       Entrées/sorties: API FastAPI, schémas, dépendances
  main.py           Point d'entrée FastAPI
tests/
  unit/             Tests unitaires du domaine et des cas d'utilisation
  integration/      Tests API et intégrations techniques

```

## Règles de dépendance

```text
interfaces -> application -> domain
infrastructure -> application/domain
domain -> aucune couche du projet
```

### Prérequis
Avant de configurer le projet, assurez-vous d'avoir installé sur votre machine :

- Python 3.10 ou supérieur
- PostgreSQL en cours d'exécution (avec un utilisateur et une base de données créés pour ce projet)


### Installation et configuration
#### Etape A: Cloner le dépôt et créer l'environnement virtuel
```bash
# 1. Cloner le projet (si ce n'est pas déjà fait)
cd IHM_backend

# 2. Créer l'environnement virtuel (.venv)
python3 -m venv .venv

# 3. Activer l'environnement virtuel
source .venv/bin/activate  # Sur Linux/macOS
# .venv\Scripts\activate  # Sur Windows
```

#### Etape B: Installer les dépendances
Le fichier requirements.txt doit inclure les dépendances majeures suivantes (FastAPI, SQLAlchemy, asyncpg pour l'async, psycopg2-binary pour Alembic/synchrone, Alembic, Pydantic-settings) :

```bash
pip install --upgrade pip
pip install -r requirements.txt
```


#### Etape C: Configurer Venv
- créer un fichier .env suivant le .env.example
- iplémenter .env avec vos variables


#### Etape D: Migration DB
```bash
alembic upgrade head
```

#### Etape E: Lancer Serveur
```bash
uvicorn src.main:app --reload
```
##### verification du serveur 
- Vérification de l'état (Health Check) :
```text
GET http://127.0.0.1:8000/api/health
```

- Documentation interactive de l'API (Swagger UI) :

```text
http://127.0.0.1:8000/docs
```