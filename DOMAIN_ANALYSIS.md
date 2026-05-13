# Analyse du domaine

Date d'analyse: 2026-05-13

## Resume executif

Le domaine contient deja de bonnes bases: plusieurs concepts metier sont modelises en entites (`Collector`, `Provider`, `Invitation`, `Evaluation`, `Publication`) et certains types sensibles sont sortis en value objects (`Email`, `MalagasyPhoneNumber`, `CinNumber`, `Nif`, `Stat`, `Rating`). C'est une bonne direction DDD.

Les principaux problemes actuels sont:

- des invariants metier incomplets ou dupliques;
- des entites trop mutables;
- des erreurs de nommage qui peuvent creer des bugs;
- des exceptions mal organisees;
- une modelisation qui melange parfois identite utilisateur, role metier et attributs administratifs;
- peu de tests sur les regles metier importantes.

## Erreurs et risques concrets

### 1. Erreur de nommage dans `Invitation`

Fichier: `src/domain/entities/invitation.py`

Le champ `reciever` est mal orthographie. Le nom correct est `receiver`.

Impact:

- API interne confuse;
- risque de bugs lors du mapping avec DTO, ORM ou JSON;
- dette technique qui se propage vite si d'autres couches consomment ce nom.

Amelioration:

- renommer `reciever` en `receiver`;
- adapter les tests et les imports;
- eventuellement conserver temporairement une compatibilite si une couche externe l'utilise deja.

### 2. Mauvais nom de classe dans `collector_publication.py`

Fichier: `src/domain/entities/collector_publication.py`

Le fichier s'appelle `collector_publication.py`, mais la classe definie est `ProviderPublication`.

Impact:

- bug probable a l'import;
- confusion entre publication de collecteur et publication de fournisseur;
- violation de lisibilite et de coherence du modele.

Amelioration:

- renommer la classe en `CollectorPublication`;
- exporter la classe dans `src/domain/entities/__init__.py` si elle fait partie de l'API domaine.

### 3. Fichier `publication_attibutes.py` mal orthographie

Fichier: `src/domain/entities/attributes/publication_attibutes.py`

Le mot `attributes` est mal ecrit dans le nom du fichier.

Impact:

- dette de nommage;
- imports moins naturels;
- risque de duplication plus tard avec un fichier `publication_attributes.py`.

Amelioration:

- renommer en `publication_attributes.py`;
- mettre a jour `src/domain/entities/attributes/__init__.py`.

### 4. Exceptions d'evaluation et de rating mal separees

Fichiers:

- `src/domain/exceptions/evaluation_exceptions.py`
- `src/domain/exceptions/rating_exceptions.py`
- `src/domain/exceptions/__init__.py`

`rating_exceptions.py` declare une classe de base nommee `EvaluationException`, alors qu'elle concerne le rating. Cela rend la hierarchie d'exceptions confuse.

Autre probleme: `SameUserTypeException` existe pour les invitations, puis est aliassee en `SameUserTypeEvaluationException` dans `__init__.py`. Cela fonctionne, mais le nom reel de la classe reste generique.

Impact:

- les exceptions deviennent difficiles a attraper proprement;
- les noms ne racontent pas clairement la regle metier;
- risque de confusion dans les logs et les tests.

Amelioration:

- creer `RatingException` comme base dans `rating_exceptions.py`;
- renommer les exceptions metier avec des noms explicites:
  - `SameRoleInvitationException`;
  - `SameRoleEvaluationException`;
  - `InvalidRatingException`.

### 5. `__all__` expose des exceptions inexistantes

Fichier: `src/domain/exceptions/__init__.py`

`__all__` contient:

- `RefreshTokenException`
- `RefreshTokenExpiredException`
- `RefreshTokenInvalidException`
- `RefreshTokenNotFoundException`
- `RefreshTokenRevokedException`

Ces classes ne sont pas importees dans le fichier et ne semblent pas exister dans `src/domain/exceptions`.

Impact:

- imports trompeurs;
- erreurs potentielles avec `from src.domain.exceptions import *`;
- documentation implicite incorrecte du module.

Amelioration:

- retirer ces noms de `__all__`;
- ou creer les exceptions manquantes si elles sont necessaires au domaine.

### 6. `InvalidCinException` n'herite pas de `CinException`

Fichier: `src/domain/exceptions/cin_number_exceptions.py`

`CinException` existe, mais `InvalidCinException` herite directement de `Exception`.

Impact:

- impossible d'attraper toutes les erreurs CIN via `except CinException`;
- hierarchie incoherente avec les autres exceptions.

Amelioration:

- faire heriter `InvalidCinException(CinException)`.

### 7. Imports inutilises

Exemples:

- `re` est importe dans `src/domain/value_objects/cin_number.py` mais non utilise;
- `InvalidStatException` est importe dans `src/domain/value_objects/nif.py` mais non utilise;
- `InvalidNifException` est importe dans `src/domain/value_objects/stat.py` mais non utilise.

Impact:

- code moins propre;
- bruit dans la lecture;
- signale un manque de linting.

Amelioration:

- supprimer les imports inutilises;
- ajouter `ruff` ou `flake8` dans le workflow.

## Analyse Clean Architecture

### Points positifs

- Le dossier `src/domain` ne depend pas d'un framework web, d'une base de donnees ou d'une librairie d'infrastructure.
- Les value objects encapsulent deja certaines validations.
- Les exceptions metier sont dans le domaine, ce qui est coherent.

### Points a corriger

Le domaine contient `hashed_password` et `RefreshToken`. Selon les frontieres choisies, ces concepts peuvent appartenir a l'authentification/application plutot qu'au coeur metier agricole. Ce n'est pas automatiquement faux, mais il faut clarifier le bounded context.

Questions a trancher:

- Le domaine actuel represente-t-il le coeur metier de la plateforme, ou aussi le contexte Auth?
- `UserBase` est-il une vraie entite metier, ou un modele d'authentification partage?
- Les tokens doivent-ils etre dans `domain/entities`, ou dans un module `auth` separe?

Amelioration recommandee:

- separer les bounded contexts si le projet grandit:
  - `identity` ou `auth` pour utilisateur, mot de passe, refresh token;
  - `marketplace` ou `publication` pour publications;
  - `reputation` pour evaluations;
  - `communication` pour discussions et messages.

## Analyse DDD

### 1. Les entites sont majoritairement anemiques

Les dataclasses portent surtout des champs. Peu de methodes expriment des comportements metier.

Exemples:

- `Invitation` valide seulement les roles a la creation, mais ne gere pas les statuts (`pending`, `accepted`, `rejected`, `expired`);
- `Evaluation` ne sait pas si l'evaluateur a reellement le droit d'evaluer l'autre utilisateur;
- `Discussion` ne garantit pas le nombre minimum de participants;
- `Message` ne valide pas le contenu vide;
- `RefreshToken` ne contient pas de comportement comme `is_expired`, `revoke`, `belongs_to_family`.

Amelioration:

- mettre les invariants dans les entites ou dans des services de domaine;
- ajouter des methodes metier explicites:
  - `invitation.accept()`;
  - `invitation.reject()`;
  - `evaluation.can_be_created_by(...)`;
  - `refresh_token.is_expired(now)`;
  - `discussion.add_message(...)`.

### 2. Roles modelises par heritage fragile

`ProviderBase`, `Collector`, `EnterpriseProvider`, `IndividualProvider` utilisent l'heritage pour representer des roles.

Risque:

- un utilisateur qui a plusieurs roles devient difficile a modeliser;
- les tests de type avec `isinstance` rendent les regles rigides;
- ajouter un nouveau role oblige a modifier plusieurs conditions.

Amelioration:

- envisager un `UserRole` ou des permissions metier;
- ou garder l'heritage mais centraliser les regles dans une methode:
  - `user.can_invite(other)`;
  - `user.can_evaluate(other)`;
  - `user.can_publish(publication_type)`.

### 3. Invariants incomplets

Plusieurs champs critiques ne sont pas valides:

- `score` dans `UserBase` peut etre negatif ou superieur a 5;
- `phone` peut etre une liste vide;
- `product_category` peut etre vide;
- `review` peut etre vide;
- `description` peut etre vide;
- `quantity` est une chaine alors qu'une quantite devrait probablement etre un nombre ou un value object;
- `Discussion.user_id` peut contenir 0, 1 ou des doublons;
- `Message.content` peut etre vide;
- `RefreshToken.duration_day` peut etre negatif;
- `RefreshToken.dt_created` est une chaine, pas un `datetime`.

Amelioration:

- ajouter des value objects:
  - `Score`;
  - `Quantity`;
  - `NonEmptyText`;
  - `TokenDuration`;
  - `Review`;
- ajouter des validations dans `__post_init__`;
- utiliser `datetime` pour les dates.

### 4. Value objects globalement bons, mais a renforcer

Les value objects sont `frozen=True`, ce qui est une bonne pratique.

Ameliorations possibles:

- `Rating` accepte actuellement `bool`, car `bool` est un sous-type de `int` en Python. `Rating(True)` serait valide. Il faut l'interdire explicitement.
- `Rating` accepte potentiellement `float("nan")` de maniere ambigue; mieux vaut verifier `math.isfinite`.
- `CinNumber`, `Nif`, `Stat` devraient gerer proprement les valeurs non-string si elles peuvent arriver depuis l'exterieur.
- `Nif` et `Stat` pourraient partager une petite logique de normalisation, mais seulement si cela evite une vraie duplication.

## Analyse SOLID

### Single Responsibility Principle

`UserBase` porte a la fois:

- identite technique (`id`, `hashed_password`);
- contact (`email`, `phone`);
- reputation (`score`);
- preferences ou activite (`product_category`).

Ce n'est pas forcement bloquant au debut, mais la classe risque de devenir trop centrale.

Amelioration:

- extraire certains concepts:
  - `ContactInfo`;
  - `Credentials` ou contexte auth;
  - `Reputation`;
  - `ProductInterests`.

### Open/Closed Principle

Les regles dans `Invitation`, `Evaluation`, `ProviderPublication` et `CollectorPublication` reposent sur `isinstance`.

Impact:

- ajouter un nouveau type d'utilisateur force a modifier les entites existantes;
- les regles sont ouvertes a la casse lors de l'evolution.

Amelioration:

- introduire des politiques metier:
  - `InvitationPolicy`;
  - `EvaluationPolicy`;
  - `PublicationPolicy`;
- ou donner aux entites utilisateur une capacite metier explicite.

### Liskov Substitution Principle

L'heritage multiple entre `EnterpriseAttributes`, `UserBase` et `ProviderBase` peut devenir fragile. `Collector` et `EnterpriseProvider` combinent des attributs d'entreprise avec des attributs utilisateur, mais `EnterpriseAttributes` possede aussi un champ `id`. Cela peut creer une ambiguite avec `UserBase.id`.

Impact:

- les constructeurs dataclass deviennent difficiles a predire;
- l'identite entreprise et l'identite utilisateur sont confondues;
- une entreprise peut avoir son propre identifiant distinct de l'utilisateur.

Amelioration:

- remplacer l'heritage `EnterpriseAttributes` par de la composition:
  - `enterprise_profile: EnterpriseProfile`;
- separer `user_id` et `enterprise_id` si les deux existent dans le metier.

### Interface Segregation Principle

Il n'y a pas encore beaucoup d'interfaces. Le point d'attention est plutot d'eviter une grosse classe `UserBase` consommee partout alors que chaque regle n'a besoin que d'un role ou d'une capacite.

Amelioration:

- passer des types plus petits aux regles metier;
- eviter que tout le domaine depende de `UserBase`.

### Dependency Inversion Principle

Le domaine ne depend pas de l'infrastructure, c'est positif. Par contre, certaines regles dependent de classes concretes (`Collector`, `ProviderBase`) via `isinstance`.

Amelioration:

- dependance vers des abstractions metier stables:
  - role;
  - permission;
  - capability;
  - policy.

## Tests

Etat observe: `python -m pytest -q` echoue car `pytest` n'est pas installe dans l'environnement courant.

Les tests existants semblent surtout verifier l'instanciation des entites et des value objects. Il manque des tests sur les invariants metier.

Tests a ajouter en priorite:

- une invitation provider -> provider doit echouer;
- une invitation collector -> collector doit echouer;
- une invitation provider -> collector doit passer;
- une evaluation entre deux utilisateurs du meme role doit echouer;
- `Rating(-1)`, `Rating(6)`, `Rating(True)`, `Rating("5")` doivent echouer selon la regle choisie;
- `Message` avec contenu vide doit echouer;
- `Discussion` avec moins de deux participants doit echouer;
- `ProviderPublication` creee par un collector doit echouer;
- `CollectorPublication` creee par un provider doit echouer.

## Priorites d'amelioration

### Priorite 1: corrections rapides

- Renommer `reciever` en `receiver`.
- Renommer `publication_attibutes.py` en `publication_attributes.py`.
- Corriger `collector_publication.py` pour definir `CollectorPublication`.
- Nettoyer `__all__` dans `src/domain/exceptions/__init__.py`.
- Faire heriter `InvalidCinException` de `CinException`.
- Remplacer `EvaluationException` par `RatingException` dans `rating_exceptions.py`.
- Supprimer les imports inutilises.

### Priorite 2: renforcer les invariants

- Valider les textes vides.
- Valider les listes vides.
- Remplacer `quantity: str | None` par un type metier plus clair.
- Remplacer les dates en `str` par `datetime`.
- Ajouter des value objects pour `Score`, `Quantity`, `Review`.
- Rendre les entites immuables quand elles representent un etat qui ne doit pas changer directement.

### Priorite 3: ameliorer le modele DDD

- Clarifier les bounded contexts: auth, publication, reputation, communication.
- Eviter l'heritage multiple pour les profils entreprise.
- Centraliser les regles de role dans des policies ou dans des methodes metier explicites.
- Ajouter les statuts d'invitation.
- Ajouter les comportements metier aux entites au lieu de simples dataclasses.

### Priorite 4: qualite et outillage

- Installer et configurer `pytest`.
- Ajouter `ruff` pour linting et formatage.
- Ajouter `mypy` ou `pyright` si le projet veut renforcer les types.
- Ajouter une CI minimale qui lance les tests et le lint.

## Exemple de direction cible

Au lieu de:

```python
if isinstance(sender, ProviderBase) and isinstance(receiver, ProviderBase):
    raise SameUserTypeException()
```

Preferer une regle plus explicite:

```python
if sender.role == receiver.role:
    raise SameRoleInvitationException()
```

Ou, si la regle devient plus complexe:

```python
InvitationPolicy.ensure_can_invite(sender, receiver)
```

Cela rend le domaine plus facile a faire evoluer quand de nouveaux roles ou de nouvelles regles apparaissent.

## Conclusion

Le domaine est sur une bonne base pour un debut de projet: les concepts principaux existent et les value objects commencent a proteger les donnees importantes. Le plus urgent est maintenant de corriger les incoherences de nommage, nettoyer les exceptions, puis renforcer les invariants metier. Ensuite, il faudra reduire la dependance aux `isinstance` et clarifier les bounded contexts pour que le modele reste propre lorsque l'application grandira.
