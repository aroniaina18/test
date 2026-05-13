# IHM Backend

Backend Python organise avec une Clean Architecture.

## Structure

```text
src/
  domain/           Regles metier pures: entites, value objects, contrats de repositories
  application/      Cas d'utilisation, DTO, ports applicatifs
  infrastructure/   Implementations techniques: base de donnees, securite, config, repositories
  interfaces/       Entrees/sorties: API FastAPI, schemas, dependances
  main.py           Point d'entree FastAPI
tests/
  unit/             Tests unitaires du domaine et des cas d'utilisation
  integration/      Tests API et integrations techniques
```

## Lancer l'API

```bash
uvicorn src.main:app --reload
```

Endpoint de verification:

```text
GET /api/health
```

## Regle de dependance

Les couches externes peuvent dependre des couches internes, mais pas l'inverse:

```text
interfaces -> application -> domain
infrastructure -> application/domain
domain -> aucune couche du projet
```
