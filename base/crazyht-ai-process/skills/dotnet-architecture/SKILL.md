---
name: dotnet-architecture
description: Concevoir l'architecture de solutions .NET en suivant les patterns Clean Architecture + Vertical Slice + CQRS + DDD. Utilise ce skill dès qu'un utilisateur veut structurer une solution .NET, ajouter un nouveau domaine, concevoir un vertical slice, prendre une décision d'architecture, évaluer l'architecture existante, ou organiser les projets d'une solution. Se déclenche aussi pour "nouveau domaine", "ajouter une feature", "organiser le code", "architecture .NET", "DDD", "CQRS", "vertical slice".
---

# Architecture .NET

Skill de conception architecturale pour solutions .NET. Ce skill **ne génère pas de code** — il conçoit, organise et documente les décisions d'architecture. Le code est produit par le skill `dotnet-clean-code`.

## Principes fondamentaux

L'architecture repose sur trois piliers combinés :

1. **Clean Architecture** — séparation stricte des responsabilités en couches concentriques, la couche domaine ne dépend de rien
2. **Vertical Slice** — chaque domaine métier est un slice autonome avec ses propres couches (Api, Applications, Domains, Infrastructure)
3. **CQRS** — séparation des lectures (Queries) et écritures (Commands) dans la couche Applications

Ces choix ne sont pas négociables. Toute nouvelle feature ou domaine DOIT suivre cette organisation.

## Quand utiliser ce skill

| Besoin | Action |
|--------|--------|
| Nouveau domaine métier | Concevoir le slice complet → lire `references/vertical-slice.md` |
| Nouvelle feature dans un domaine | Identifier où elle se place dans le slice existant |
| Décision d'architecture | Rédiger un ADR → utiliser `assets/templates/architecture-decision.md.tmpl` |
| Évaluer l'architecture existante | Lancer l'agent `agents/architecture-analyzer.md` |
| Nouvelle brique technique | Utiliser les skills de spec (retro-spec-component, tech-spec-scratch) pour documenter |
| Comprendre un pattern | Lire la référence du skill ou la spec technique du projet |

## Organisation d'une solution

La solution suit cette structure :

```
Solution/
├── Directory.Build.props          # Config globale (target: net10.0, nullable, analyzers)
├── Directory.Build.targets        # Targets de build
├── Directory.Packages.props       # Central Package Management
├── {Solution}.slnx                # Fichier solution
├── src/
│   ├── Commons/                   # Librairies partagées (Commons.*)
│   │   ├── Commons.Core/         # Mediator, Result, Validation, Identity
│   │   ├── Commons.Domains/      # Entity base, StronglyTypedId, AggregateRoot
│   │   ├── Commons.AspNetCore/   # HTTP, Security, ResultExtensions
│   │   ├── Commons.EntityFramework/ # EF Core utils, filtering, sorting
│   │   ├── Commons.Json/         # Serialization helpers
│   │   ├── Commons.Specifications/ # Query specifications
│   │   ├── Commons.Testing/      # Test utilities partagées
│   │   └── Commons.ServiceDefaults/ # Aspire, OpenTelemetry, Health
│   ├── Host/                     # AppHost (Aspire orchestration)
│   ├── Frontend/                 # React monorepo
│   └── {Domain}/                 # Un dossier par domaine métier (vertical slice)
│       ├── {Domain}.Api/
│       ├── {Domain}.Applications/
│       ├── {Domain}.Domains/
│       ├── {Domain}.Infrastructure/
│       └── {Domain}.Migrator/
├── tests/                        # Miroir de src/
│   ├── Commons/
│   └── {Domain}/
└── tools/                        # Outils internes (mocks, seeders, etc.)
```

Pour le détail complet → lire `references/solution-structure.md`

## Structure d'un Vertical Slice

Chaque domaine métier est organisé en 4 projets + 1 migrator :

```
{Domain}/
├── {Domain}.Api/              # Endpoints Minimal API + Contracts
│   ├── Contracts/            # Response records (internal sealed record)
│   └── Endpoints/
├── {Domain}.Applications/     # CQRS : Commands, Queries, Handlers, DTOs
│   ├── Commands/
│   ├── Queries/
│   ├── Handlers/
│   ├── Repositories/         # Interfaces uniquement
│   ├── Validators/
│   └── Dtos/
├── {Domain}.Domains/          # Entités pures, Value Objects, Events
│   ├── Entities/
│   └── Entities/Ids/
├── {Domain}.Infrastructure/   # EF Core, Repository implémentations
│   ├── Data/
│   │   ├── {Domain}DbContext.cs
│   │   ├── Configurations/
│   │   └── Repositories/    # Implémentations sealed des repository interfaces
│   └── Migrations/
└── {Domain}.Migrator/         # Runner de migrations + seeders
```

Pour le détail complet → lire `references/vertical-slice.md`

## Dépendances entre couches

```
Api → Infrastructure → Applications → Domains
Api → Applications   (raccourci direct)
         ↓                    ↓              ↓
    Commons.AspNetCore   Commons.Core    Commons.Domains
                         Commons.EntityFramework
                         Commons.Specifications
```

Règles strictes :
- **Domains** ne référence AUCUN projet sauf Commons.Domains — c'est la couche la plus interne
- **Applications** référence Domains + Commons.Core (jamais Infrastructure)
- **Infrastructure** référence Applications + Domains + Commons.EntityFramework
- **Api** référence Infrastructure (pour le DI registration) ET Applications (utilisation directe)

## Spécifications techniques du projet

Les spécifications techniques (briques de la stack : Mediator, Result pattern, StronglyTypedId, Validation, etc.) sont **stockées dans le repo du projet**, pas dans ce skill. Elles évoluent avec la stack technique du projet.

### Où les trouver

Chemin par défaut : `docs/technical-specifications/`

Ce chemin est overridable via le `CLAUDE.md` du projet :
```markdown
## Technical Specifications
technical-specifications-path: path/to/specs/
```

### Workflow

1. **Avant de concevoir** — lire les specs techniques du projet courant pour connaître les briques disponibles
2. **Nouvelle brique** — créer une spec via `assets/templates/technical-specification.md.tmpl` et l'ajouter dans le dossier du projet
3. **Brique existante** — lire la spec correspondante avant de l'utiliser dans la conception

### Si aucune spec n'existe

Si le projet n'a pas encore de dossier de specs techniques :
1. Proposer de le créer (`docs/technical-specifications/`)
2. Suggérer d'utiliser les skills de spec (`retro-spec-component`, `tech-spec-scratch`) pour documenter les briques existantes

## Conventions non négociables

Ces conventions s'appliquent à TOUTE décision d'architecture :

- **Multi-tenant** — toute entité de tenant hérite de la **classe de base porteuse de la clé de tenant**, dont le nom vient du **langage ubiquitaire du produit** (`.ai/context.md`) : `SiteEntity<TId>`, `TenantEntity<TId>`, `OrganizationScopedEntity<TId>`… Sauf exceptions justifiées
- **Sealed** — toutes les classes d'implémentation sont `sealed`
- **Pas de service layer** — les handlers CQRS exécutent la logique métier directement
- **1 handler = 1 fichier** — pas de handlers multi-commandes
- **1 endpoint = 1 fichier** — classe interne sealed avec méthode statique `Map()`
- **Endpoint groups** — chaque domaine expose un `EndpointExtensions` avec `MapGroup()`, `WithTags()`, `RequireAuthorization()`
- **Wiring centralisé** — `WebApplicationExtensions` dans le Host enregistre tous les endpoint groups
- **Repository interface dans Applications** — implémentation sealed dans Infrastructure
- **ConfigureAwait(false)** — sur tous les appels async
- **Central Package Management** — versions centralisées dans Directory.Packages.props
- **Configuration par env vars** — préférer les variables d'environnement aux connection strings hardcodées ou commentées dans appsettings.json

## Target Framework

La solution cible **.NET 10** (`net10.0`). Ce choix impacte :
- Les images Docker SDK/runtime à utiliser dans le CI
- Les fonctionnalités C# 12/13 disponibles (collection expressions, primary constructors, `field` keyword)
- La version d'Aspire (compatible .NET 10)

## Directory.Build.props

Les propriétés gérées centralement dans `Directory.Build.props` ne doivent **PAS** apparaître dans les `.csproj` individuels :
- `TargetFramework` → `net10.0`
- `Nullable` → `enable`
- `ImplicitUsings` → `enable`
- `TreatWarningsAsErrors` → `true` (sauf projets de test)
- Analysers (Roslyn, SonarAnalyzer) → configurés globalement

Si un `.csproj` override ces propriétés, c'est un bug de gouvernance.

## Projets Migrator

Chaque domaine a un `{Domain}.Migrator/` — runner de migrations + seeders.

Conventions :
- **`--startup-project` obligatoire** — toujours spécifier le startup project quand on lance `dotnet ef` depuis un projet qui n'est pas le Host
- **Seeders** — les données de référence sont injectées par le Migrator, pas par des scripts SQL manuels
- **Historique des migrations conservé** — ne pas régénérer from scratch, les migrations sont un historique incrémental du schéma

## Projets Benchmark (optionnel)

Les projets de benchmark (suffix `.Benchmarks`) ne sont pas obligatoires mais recommandés pour les briques critiques (sérialisation, filtrage, requêtes).

Structure si présent :
```
tests/
└── {Domain}/
    └── {Domain}.Benchmarks/
```

Convention : utiliser BenchmarkDotNet, pas de benchmark maison.

## Workflow de conception

Quand on te demande de concevoir une architecture :

1. **Comprendre le besoin** — poser des questions pour clarifier le périmètre, les entités, les flux
2. **Identifier le type** — nouveau domaine (slice) ? nouvelle feature ? nouvelle brique Commons ?
3. **Concevoir** — lire les références pertinentes, proposer une structure
4. **Documenter** — rédiger un ADR si c'est une décision significative
5. **Valider** — présenter la proposition à l'utilisateur AVANT toute implémentation
6. **Transmettre** — le skill `dotnet-clean-code` prend le relais pour le code

## Références et spécifications

Toujours charger le fichier pertinent avant de répondre :

- `references/solution-structure.md` — détails organisation solution, namespaces, projets
- `references/vertical-slice.md` — structure détaillée d'un slice, exemples
- `references/ddd-patterns.md` — Entities, Value Objects, Aggregates, Domain Events
- `references/cqrs-patterns.md` — Commands, Queries, Handlers, pipeline Mediator
- `references/infrastructure.md` — Repository, EF Core, configurations, migrations
- `references/dependency-injection.md` — registrations, lifetime, composition root
- `{projet}/docs/technical-specifications/*` — briques techniques spécifiques au projet (mediator, result, validation, etc.)
