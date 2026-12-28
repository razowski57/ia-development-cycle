---
name: dotnet-clean-code
description: Générer du code .NET propre et conforme aux conventions de la stack (Clean Architecture, Vertical Slice, CQRS, DDD). Utilise ce skill dès qu'un utilisateur veut écrire du code .NET, créer une entité, ajouter un endpoint, un handler CQRS, un repository, un validator, ou scaffolder un vertical slice. Se déclenche aussi pour "créer un endpoint", "ajouter une commande", "nouvelle entité", "scaffolder", "générer du code .NET", "refactorer", "implémenter".
---

# .NET Clean Code

Skill de génération de code .NET conforme aux conventions de la stack. Ce skill **produit du code** — la conception est faite par le skill `dotnet-architecture`.

## Prérequis

1. Lire les specs techniques du projet si elles existent (`docs/technical-specifications/`, overridable via CLAUDE.md)
2. Consulter le code existant du projet pour s'aligner sur le style en place

## Règles de formatage critiques

### Indentation & espacement
- **2 espaces** d'indentation (PAS 4, PAS de tabs), **max 100 caractères** par ligne
- Line endings **LF**, encodage **UTF-8**, newline en fin de fichier
- 1 ligne vide entre méthodes/sections logiques, pas de lignes vides multiples

### Namespaces & usings
- **File-scoped namespaces** : `namespace X.Y.Z;` — namespace = chemin du dossier, `#pragma warning disable IDE0130` interdit
- Usings triés alphabétiquement, System.* en premier, jamais de noms fully qualified

### Braces & expressions
- **Egyptian style** `{` sur la même ligne, **braces obligatoires** même pour une ligne
- Pas d'espace avant `:`, espace après pour l'héritage
- Expression-bodied members (`=>`) pour les méthodes/propriétés d'une seule expression

### Constructeurs
- **Primary constructors** (C# 12) pour handlers, repositories, classes avec DI
- **Field initializers** : `private readonly IRepo _Repo = repo ?? throw new ArgumentNullException(nameof(repo));`
- `ArgumentNullException.ThrowIfNull(param)` dans les méthodes (pas les constructeurs)

### Style rules
- **`var` partout** (type évident), **jamais `this.`**, **`using var`** pour `IDisposable`
- **Switch expressions**, **implicit `new()`**, **pattern matching**, **index/range**, **collection expressions** (C# 12)
- **Accessibility modifiers explicites** sur tous les membres

### Types
- `sealed` sur toutes les implémentations, `sealed record` pour Commands/Queries/DTOs/StronglyTypedIds
- `internal` pour l'infrastructure, `required` pour les propriétés obligatoires
- **Multi-tenant** — les entités de tenant héritent de la **classe de base de tenant du produit** (nom déclaré dans `.ai/context.md`) sauf exceptions justifiées

## Conventions de nommage

| Élément | Convention | Exemple |
|---------|-----------|---------|
| Champs privés instance/statiques | `_PascalCase` | `_Repository`, `_Logger` |
| Champs privés static readonly | `PascalCase` (sans `_`) | `DefaultTimeout` |
| Variables locales | `camelCase` | `result`, `campaignId` |
| Constantes | `PascalCase` | `NameMaxLength` |
| Interfaces / Génériques | `IPascalCase` / `TPascalCase` | `IKycReviewRepository`, `TRequest` |
| Méthodes async | `{Name}Async` | `GetByIdAsync` |
| Commands / Queries | `{Action}{Entity}Command` / `Query` | `CreateCampaignCommand` |
| Handlers | `{Message}Handler` | `CreateCampaignCommandHandler` |
| Repositories | `I{Entity}Repository` / `{Entity}Repository` | `ICampaignRepository` |
| Configurations EF | `{Entity}Configuration` | `CampaignConfiguration` |
| Validators | `{Message}Validator` | `CreateCampaignCommandValidator` |
| Endpoints | `{Verb}{Entity}.cs` | `GetKycComparison.cs` |
| StronglyTypedIds | `{Entity}Id` | `CampaignId` |
| DTOs / Responses | `public sealed record` / `internal sealed record` | `CivilityDto`, `CivilityResponse` |

## Patterns de code

Lire le fichier de référence correspondant **avant** de générer du code :

| Pattern | Référence |
|---------|-----------|
| Entité + StronglyTypedId | `references/entity-patterns.md` |
| Command + Handler | `references/cqrs-command-patterns.md` |
| Query + Handler | `references/cqrs-query-patterns.md` |
| Endpoint + Contracts + Wiring | `references/endpoint-patterns.md` |
| Repository | `references/repository-patterns.md` |
| EF Configuration | `references/ef-configuration-patterns.md` |
| Validator (structure, fluent, DI) | `references/validator-patterns.md` |
| DI Registration | `references/di-registration-patterns.md` |
| XML Documentation | `references/xml-doc-patterns.md` |
| Logging | `references/logging-patterns.md` |

## SOLID appliqué
- **S** — 1 handler = 1 message, 1 endpoint = 1 route
- **O** — extensible via décorateurs Mediator, pas par héritage
- **L** — classes sealed empêchent la substitution incorrecte
- **I** — interfaces fines (pas de CRUD générique aveugle)
- **D** — injection par constructeur, pas de Service Locator

## Async/Await
- `ConfigureAwait(false)` sur **tous** les await, `CancellationToken` propagé partout
- Laisser remonter `OperationCanceledException`, JAMAIS `async void` / `.Result` / `.Wait()`

## Null safety
- `nullable enable` partout, `ArgumentNullException.ThrowIfNull()` en début de méthode publique
- `?` pour nullable, `!` interdit sauf cas justifié, pattern matching `if (entity is null)`

## Gestion d'erreurs
- `Result<T>` pour erreurs métier (jamais throw dans handlers), exceptions = bugs uniquement
- `Result.Try()` pour legacy, `Result.Match()` dans endpoints pour HTTP response

## Suppression de warnings
- Zéro tolérance (TreatWarningsAsErrors), `#pragma warning disable` avec justification obligatoire, scope minimal

## Performance
- Collections pré-dimensionnées, `StringBuilder` en boucle, `FrozenDictionary`/`FrozenSet` pour statiques
- `TimeProvider` pour testabilité du temps

## Reflection
- Helper `MI.Of()` (`Commons.Core.Common`), stocker en `static readonly`
- Préférence : MI.Of > Expression > Delegate cast > Reflection by name

## Scaffolding

Utiliser l'agent `agents/code-scaffolder.md` pour créer un vertical slice complet ou ajouter une feature.

## Checklist qualité

- [ ] Fichier dans le bon dossier, namespace = chemin, 2 espaces, file-scoped namespace
- [ ] Nommage conforme, `sealed` sur implémentations, `internal` sur infrastructure, `_PascalCase`
- [ ] `ConfigureAwait(false)` partout, `CancellationToken` propagé, pas de `.Result`/`.Wait()`
- [ ] `ArgumentNullException.ThrowIfNull()`, `Result<T>`, XML doc sur types publics, zéro warnings
