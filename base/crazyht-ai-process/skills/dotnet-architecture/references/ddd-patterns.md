# Patterns DDD

## Entités

Une entité est un objet avec une identité propre qui persiste dans le temps.

### Règles

- Hérite de `Entity<TId>`, ou de la **classe de base de tenant du produit** si l'entité est multi-tenant
- L'identifiant est un StronglyTypedId (jamais un Guid/int nu)
- Les propriétés sont en lecture seule depuis l'extérieur — modification via méthodes métier
- Le constructeur valide les invariants
- Pas d'annotations EF Core sur l'entité — la configuration est dans Infrastructure

### Hiérarchie des classes de base

```
Entity<TId>
  └── {TenantEntity}<TId>    # Ajoute la clé de tenant pour le multi-tenancy
                             # Nom de la classe ET de la clé sont définis
                             # par le produit : SiteEntity/SiteId,
                             # TenantEntity/OrganizationId…
                             # → source de vérité : .ai/context.md
```

Voir `docs/technical-specifications/spec-technique-commons-domain-persistence-v1_0.md` pour le détail des classes de base.

## StronglyTypedIds

Chaque entité a son propre type d'identifiant.

### Règles

- `sealed record` héritant de `StronglyTypedId<TId, Guid>`
- Factory `New()` pour créer une nouvelle instance
- `Empty` statique pour la valeur par défaut
- Rangés dans `{Domain}.Domains/Entities/Ids/`

Voir `docs/technical-specifications/spec-technique-commons-domain-stronglytypedid-v1_0.md` pour le détail.

## Value Objects

Un value object est défini par ses attributs, pas par une identité.

### Règles

- `sealed record` (immutabilité garantie par le langage)
- Pas d'identifiant
- Égalité structurelle (comparaison par valeurs)
- Validation dans le constructeur ou factory method
- Peut être un owned type en EF Core

### Exemples de Value Objects

- Adresse (rue, ville, code postal, pays)
- Money (montant, devise)
- DateRange (début, fin)
- Email (valeur validée)

## Aggregates

Un aggregate est un cluster d'entités traitées comme une unité pour les modifications de données.

### Règles

- L'aggregate root est le seul point d'entrée
- Les entités internes ne sont pas accessibles directement depuis l'extérieur
- Un repository existe uniquement pour l'aggregate root
- Les modifications passent par l'aggregate root qui maintient les invariants
- Les transactions sont limitées à un seul aggregate

### Identifier un aggregate

Poser ces questions :
1. Quelles entités doivent être modifiées ensemble (transactionnellement) ?
2. Quelles sont les invariants métier qui lient ces entités ?
3. Quelle entité est le point d'entrée naturel ?

## Domain Events

Un domain event signale qu'il s'est passé quelque chose de significatif dans le domaine.

### Règles

- `sealed record` nommé au passé : `{Entity}{Action}Event` (ex: `CampaignCreatedEvent`)
- Émis par l'aggregate root après une modification
- Traité de manière asynchrone (eventual consistency entre aggregates)
- Ne contient que les données nécessaires (pas l'entité entière)

## Bounded Contexts

Un bounded context est une frontière explicite dans laquelle un modèle de domaine est défini.

### Mapping vers la solution

- 1 bounded context = 1 vertical slice
- Chaque slice a son propre vocabulaire (ubiquitous language)
- Les entités de même nom dans des slices différents peuvent avoir des structures différentes
- La communication entre bounded contexts passe par des events ou des contrats partagés (DTOs dans Commons si nécessaire)

## Anti-patterns à éviter

- **Anemic domain model** — entités sans logique métier, toute la logique dans les handlers
- **God entity** — une entité qui fait tout, trop de responsabilités
- **Shared mutable state** — entités modifiées par plusieurs aggregates
- **Primitive obsession** — utiliser des types primitifs au lieu de Value Objects
- **Aggregate trop large** — inclure trop d'entités dans un aggregate (performance + contention)
