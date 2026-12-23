# Patterns CQRS

## Principes

- **Commands** (écriture) : modifient l'état, retournent `Result<T>` (souvent `Result<Unit>` ou `Result<{Entity}Id>`)
- **Queries** (lecture) : lisent l'état, retournent `Result<T>` (DTOs, jamais des entités)
- Séparation stricte : un handler ne fait JAMAIS les deux

## Commands

### Structure

```
Commands/
└── {Feature}/
    ├── Create{Entity}Command.cs
    ├── Update{Entity}Command.cs
    └── Delete{Entity}Command.cs
```

### Conventions

- `sealed record` implémentant `ICommand<T>`
- Nommage : `{Action}{Entity}Command`
- Contient uniquement les données nécessaires (pas de services, pas de logique)
- Les identifiants sont des StronglyTypedIds
- Les propriétés optionnelles utilisent `?` (nullable)

### Exemples de nommage

| Action | Convention | Exemple |
|--------|-----------|---------|
| Créer | `Create{Entity}Command` | `CreateCampaignCommand` |
| Modifier | `Update{Entity}Command` | `UpdateKycReviewNoteCommand` |
| Supprimer | `Delete{Entity}Command` | `DeleteCampaignCommand` |
| Action métier | `{Entity}{Action}Command` | `KycReviewActionCommand` |

## Queries

### Structure

```
Queries/
└── {Feature}/
    ├── Get{Entity}Query.cs
    ├── List{Entity}Query.cs
    └── Count{Entity}Query.cs
```

### Conventions

- `sealed record` implémentant `IQuery<T>`
- Nommage : `{Action}{Entity}Query`
- Les queries de liste incluent les paramètres de pagination/filtrage

### Exemples de nommage

| Action | Convention | Exemple |
|--------|-----------|---------|
| Obtenir un | `Get{Entity}Query` | `GetKycReviewQuery` |
| Lister | `List{Entity}Query` | `ListCampaignsQuery` |
| Compter | `Count{Entity}Query` | `CountKycReviewsQuery` |

## Handlers

### Structure

```
Handlers/
└── {Feature}/
    ├── Create{Entity}CommandHandler.cs
    ├── Get{Entity}QueryHandler.cs
    └── ...
```

### Conventions

- `sealed class` implémentant `IRequestHandler<TRequest, TResponse>`
- 1 handler par message (commande ou query)
- Le constructeur reçoit les dépendances via DI (repositories, logger)
- Retourne toujours `Result<T>`
- `ConfigureAwait(false)` sur tous les await
- `ArgumentNullException.ThrowIfNull()` sur le request en entrée
- `CancellationToken` propagé à tous les appels async

### Ce que fait un handler

**Command handler :**
1. Valider les inputs (via le validator pipeline)
2. Charger les entités nécessaires
3. Exécuter la logique métier
4. Persister les changements
5. Retourner le résultat

**Query handler :**
1. Construire la requête
2. Exécuter via le repository (AsNoTracking)
3. Mapper vers les DTOs
4. Retourner le résultat

### Ce qu'un handler ne fait PAS

- Pas de validation HTTP (c'est le rôle de l'endpoint)
- Pas d'accès direct au DbContext (passer par le repository)
- Pas de logique de présentation (pas de formatage de réponse HTTP)
- Pas d'appels à d'autres handlers (composition interdite)

## Pipeline Mediator

Le mediator custom exécute un pipeline de décorateurs autour du handler :

```
Request → Validation → Logging → Authentication → Handler → Response
```

Voir `docs/technical-specifications/spec-technique-commons-core-mediator-v1_0.md` pour le détail du pipeline.

## DTOs

### Conventions

- Définis dans `Dtos/` dans la couche Applications
- Nommage descriptif : `{Entity}Response`, `{Entity}Request`, `{Entity}SummaryResponse`
- Jamais les entités du domaine exposées directement
- Les DTOs sont des `record` ou des classes simples (pas sealed obligatoire)
- Mapping entité → DTO dans le handler

## Validators

### Conventions

- Définis dans `Validators/` dans la couche Applications
- Nommage : `{Command|Query}Validator`
- Implémentent `Validator<T>`
- Exécutés automatiquement par le pipeline Mediator avant le handler
- Retournent `ValidationResult` avec les erreurs

Voir `docs/technical-specifications/validation.md` pour le détail.
