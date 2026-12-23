# Structure d'un Vertical Slice

## Vue d'ensemble

Un vertical slice est un domaine métier autonome. Il contient toutes les couches nécessaires, de l'API à la base de données. Chaque slice est indépendant des autres slices — ils communiquent uniquement via les Commons.

## Structure complète

```
{Domain}/
├── {Domain}.Api/
│   ├── {Domain}.Api.csproj
│   └── Endpoints/
│       ├── {Feature}/
│       │   ├── Get{Entity}.cs
│       │   ├── Post{Entity}.cs
│       │   ├── Put{Entity}.cs
│       │   └── Delete{Entity}.cs
│       └── {Feature}Endpoints.cs      # RouteGroupBuilder registration
│
├── {Domain}.Applications/
│   ├── {Domain}.Applications.csproj
│   ├── Commands/
│   │   └── {Feature}/
│   │       ├── Create{Entity}Command.cs
│   │       ├── Update{Entity}Command.cs
│   │       └── Delete{Entity}Command.cs
│   ├── Queries/
│   │   └── {Feature}/
│   │       ├── Get{Entity}Query.cs
│   │       ├── List{Entity}Query.cs
│   │       └── Count{Entity}Query.cs
│   ├── Handlers/
│   │   └── {Feature}/
│   │       ├── Create{Entity}CommandHandler.cs
│   │       ├── Get{Entity}QueryHandler.cs
│   │       └── ...
│   ├── Validators/
│   │   └── {Feature}/
│   │       ├── Create{Entity}CommandValidator.cs
│   │       └── ...
│   ├── Repositories/                  # INTERFACES uniquement
│   │   └── I{Entity}Repository.cs
│   └── Dtos/
│       └── {Feature}/
│           ├── {Entity}Response.cs
│           └── {Entity}Request.cs
│
├── {Domain}.Domains/
│   ├── {Domain}.Domains.csproj
│   └── Entities/
│       ├── {Entity}.cs
│       ├── {RelatedEntity}.cs
│       └── Ids/
│           ├── {Entity}Id.cs
│           └── {RelatedEntity}Id.cs
│
├── {Domain}.Infrastructure/
│   ├── {Domain}.Infrastructure.csproj
│   ├── Data/
│   │   ├── {Domain}DbContext.cs
│   │   ├── Configurations/
│   │   │   ├── {Entity}Configuration.cs
│   │   │   └── {RelatedEntity}Configuration.cs
│   │   └── Repositories/
│   │       └── {Entity}Repository.cs  # Implémentation sealed
│   └── Migrations/
│
└── {Domain}.Migrator/
    ├── {Domain}.Migrator.csproj
    └── Program.cs                     # Runner + seeders
```

## Dépendances entre projets d'un slice

```
Api ──→ Applications ──→ Domains
 │           │
 │           ↓
 │      Commons.Core
 │      Commons.Domains
 │
 └──→ Infrastructure ──→ Applications
            │                  ↓
            ↓              Domains
      Commons.EntityFramework
      Commons.Specifications
```

## Couche Api

**Responsabilité** : routage HTTP, binding des paramètres, délégation au Mediator.

- 1 fichier = 1 endpoint (classe interne sealed, méthode statique)
- Pas de logique métier — uniquement : parse request → mediator → map response
- RouteGroupBuilder pour grouper les endpoints d'une feature
- OpenAPI documentation via `.WithName()`, `.WithSummary()`, `.Produces<T>()`

## Couche Applications

**Responsabilité** : orchestration de la logique métier via CQRS.

- Commands (écriture) : `sealed record` implémentant `ICommand<T>`
- Queries (lecture) : `sealed record` implémentant `IQuery<T>`
- Handlers : `sealed class` implémentant `IRequestHandler<TRequest, TResponse>`
- 1 handler par commande/query — JAMAIS de handler multi-messages
- Les handlers retournent toujours `Result<T>`
- Les interfaces de repository sont définies ici (pas dans Domains)
- Les DTOs de réponse sont définis ici

## Couche Domains

**Responsabilité** : modèle de domaine pur.

- Entités avec `Entity<TId>` ou la **classe de base de tenant du produit** comme base
- StronglyTypedIds dans le sous-dossier `Ids/`
- Value Objects si pertinent
- Domain Events si pertinent
- AUCUNE dépendance framework (pas d'EF Core, pas d'ASP.NET)
- Seule dépendance autorisée : `Commons.Domains`

## Couche Infrastructure

**Responsabilité** : implémentation des contrats définis dans Applications.

- DbContext sealed internal
- Configurations EF Core : 1 fichier par entité, `IEntityTypeConfiguration<T>`
- Repositories : implémentation sealed des interfaces définies dans Applications
- Migrations code-first

## Migrator

**Responsabilité** : exécuter les migrations et seeder les données de référence.

- Projet console standalone
- Référence Infrastructure pour le DbContext
- Seeders pour les données initiales

## Quand créer un nouveau slice

Créer un nouveau slice quand :
- Le domaine métier est distinct et autonome
- Il a ses propres entités, son propre cycle de vie
- Il peut évoluer indépendamment des autres domaines

NE PAS créer un slice pour :
- Une feature qui appartient à un domaine existant → l'ajouter dans le slice existant
- Un composant technique transversal → l'ajouter dans Commons.*
- Un outil interne → l'ajouter dans tools/
