# Infrastructure — EF Core, Repositories, Migrations

## DbContext

### Conventions

- 1 DbContext par domaine (vertical slice)
- `sealed internal class`
- Nommage : `{Domain}DbContext`
- Configure les conventions globales (StronglyTypedIds, audit fields, soft delete)
- Référence les configurations via `ApplyConfigurationsFromAssembly()`

### Shared DbContext

Si plusieurs domaines partagent la même base de données, un DbContext partagé peut exister dans Commons ou dans un projet dédié. Chaque domaine enregistre ses configurations dans ce contexte.

## Entity Type Configurations

### Structure

```
Data/
├── {Domain}DbContext.cs
└── Configurations/
    ├── {Entity}Configuration.cs
    └── {RelatedEntity}Configuration.cs
```

### Conventions

- `internal sealed class` implémentant `IEntityTypeConfiguration<T>`
- 1 fichier par entité
- Constantes pour les magic values : `private const int NameMaxLength = 200;`
- `ArgumentNullException.ThrowIfNull(builder)` en début de `Configure()`
- `DeleteBehavior.Restrict` explicite sur les foreign keys (pas de cascade par défaut)
- `AsSplitQuery()` configuré sur les navigations avec includes multiples

### Ordre de configuration

1. Table et clé primaire
2. Propriétés requises avec contraintes (MaxLength, IsRequired)
3. Relations (HasOne/HasMany) avec DeleteBehavior
4. Index
5. Owned types
6. Shadow properties

## Repositories

### Interface (dans Applications)

```
Repositories/
└── I{Entity}Repository.cs
```

- Définit les opérations de persistence pour un aggregate root
- Ne contient que les méthodes nécessaires (pas de CRUD générique aveugle)
- Retourne `Task<T>` avec CancellationToken

### Méthodes typiques

| Méthode | Usage |
|---------|-------|
| `GetByIdAsync(TId, CancellationToken)` | Charger une entité avec ses relations |
| `ListAsync(ListRequest, ILogger, CancellationToken)` | Liste paginée avec filtres |
| `CountAsync(ListRequest, ILogger, CancellationToken)` | Compter avec filtres |
| `AddAsync(TEntity, CancellationToken)` | Ajouter une entité |
| `SaveChangesAsync(CancellationToken)` | Persister les modifications |

### Implémentation (dans Infrastructure)

```
Repositories/
└── {Entity}Repository.cs
```

- `sealed class` interne
- Reçoit le DbContext et le ILogger via DI
- `AsNoTracking()` pour les queries de lecture
- `Include().ThenInclude()` pour le chargement eager
- `AsSplitQuery()` pour éviter le produit cartésien
- `ConfigureAwait(false)` sur tous les appels async
- Filtering et sorting via `IEntityFilteringService`, `IEntitySortingService`

## Migrations

### Organisation

```
Migrations/
├── {Timestamp}_{Description}.cs
└── {Timestamp}_{Description}.Designer.cs
```

### Conventions

- Code-first : les migrations sont générées depuis le modèle
- Nommage descriptif de la migration : `AddCampaignTable`, `AddKycReviewStatus`
- Le Migrator est un projet console qui exécute les migrations au démarrage
- Les données de seed sont dans le Migrator, pas dans les migrations

### Migrator

Le Migrator est un projet standalone qui :
1. Applique les migrations EF Core pending
2. Exécute les seeders pour les données de référence
3. Est exécuté avant l'API dans le pipeline de déploiement (via Aspire en local)

## Filtering & Sorting

Le framework de filtering/sorting dans `Commons.EntityFramework` permet :
- Filtrage dynamique via `ListRequest` (champs, opérateurs, valeurs)
- Tri dynamique par colonne
- Pagination (offset/limit)
- Extensible par domaine via les services `IEntityFilteringService`, `IEntitySortingService`

## Anti-patterns à éviter

- **Repository générique aveugle** — un `IRepository<T>` avec toutes les opérations CRUD, même non utilisées
- **DbContext dans les handlers** — toujours passer par le repository
- **Lazy loading** — désactivé, utiliser Include/ThenInclude explicites
- **Cascade delete** — toujours Restrict, gérer la suppression explicitement
- **Migrations manuelles** — ne pas modifier les fichiers de migration générés
