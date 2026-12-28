# Patterns — Repository

## Interface (dans Applications)

```csharp
namespace {Domain}.Applications.Repositories;

/// <summary>
/// Repository pour les opérations de persistence sur <see cref="{Entity}"/>.
/// </summary>
public interface I{Entity}Repository {
  /// <summary>Récupère un(e) {Entity} par son identifiant.</summary>
  Task<{Entity}?> GetByIdAsync(
    {Entity}Id id,
    CancellationToken cancellationToken = default);

  /// <summary>Liste les {Entity} avec filtrage et pagination.</summary>
  Task<IReadOnlyList<{Entity}>> ListAsync(
    ListRequest request,
    ILogger logger,
    CancellationToken cancellationToken = default);

  /// <summary>Compte les {Entity} selon les critères.</summary>
  Task<int> CountAsync(
    ListRequest request,
    ILogger logger,
    CancellationToken cancellationToken = default);

  /// <summary>Ajoute un(e) {Entity}.</summary>
  Task AddAsync(
    {Entity} entity,
    CancellationToken cancellationToken = default);

  /// <summary>Persiste les modifications.</summary>
  Task SaveChangesAsync(
    CancellationToken cancellationToken = default);
}
```

## Implémentation (dans Infrastructure, primary constructor)

```csharp
namespace {Domain}.Infrastructure.Data.Repositories;

/// <summary>
/// Implémentation EF Core de <see cref="I{Entity}Repository"/>.
/// </summary>
internal sealed class {Entity}Repository(
  {Domain}DbContext context,
  IEntityFilteringService entityFilteringService,
  IEntitySortingService entitySortingService): I{Entity}Repository {

  private readonly {Domain}DbContext _Context = context
    ?? throw new ArgumentNullException(nameof(context));
  private readonly IEntityFilteringService _EntityFilteringService = entityFilteringService
    ?? throw new ArgumentNullException(nameof(entityFilteringService));
  private readonly IEntitySortingService _EntitySortingService = entitySortingService
    ?? throw new ArgumentNullException(nameof(entitySortingService));

  public async Task<{Entity}?> GetByIdAsync(
    {Entity}Id id,
    CancellationToken cancellationToken = default) {

    return await _Context.{Entities}
      .Include(e => e.{RelatedEntity})
      .AsSplitQuery()
      .FirstOrDefaultAsync(e => e.Id == id, cancellationToken)
      .ConfigureAwait(false);
  }

  public async Task<IReadOnlyList<{Entity}>> ListAsync(
    ListRequest request,
    ILogger logger,
    CancellationToken cancellationToken = default) {

    try {
      logger.LogEntityQueryStarted(nameof({Entity}));

      var query = _Context.{Entities}
        .AsNoTracking()
        .AsSplitQuery();

      query = _EntityFilteringService.Apply(query, request);
      query = _EntitySortingService.Apply(query, request);

      return await query
        .ToListAsync(cancellationToken)
        .ConfigureAwait(false);
    } catch (OperationCanceledException) {
      logger.LogEntityQueryCancelled(nameof({Entity}));
      throw;
    }
  }

  public async Task<int> CountAsync(
    ListRequest request,
    ILogger logger,
    CancellationToken cancellationToken = default) {

    var query = _Context.{Entities}
      .AsNoTracking();

    query = _EntityFilteringService.Apply(query, request);

    return await query
      .CountAsync(cancellationToken)
      .ConfigureAwait(false);
  }

  public async Task AddAsync(
    {Entity} entity,
    CancellationToken cancellationToken = default) {

    ArgumentNullException.ThrowIfNull(entity);

    await _Context.{Entities}
      .AddAsync(entity, cancellationToken)
      .ConfigureAwait(false);
  }

  public async Task SaveChangesAsync(
    CancellationToken cancellationToken = default) {

    await _Context
      .SaveChangesAsync(cancellationToken)
      .ConfigureAwait(false);
  }
}
```

## Règles

- Interface dans `{Domain}.Applications/Repositories/`
- Implémentation `internal sealed` dans `{Domain}.Infrastructure/Data/Repositories/` (convention cible — certains modules legacy utilisent encore `Infrastructure/Repositories/`)
- **Primary constructor** C# 12 avec field initializers `?? throw new`
- `AsNoTracking()` pour les queries de lecture
- `AsSplitQuery()` pour les includes multiples
- `ConfigureAwait(false)` sur tous les await
- Pas de méthodes CRUD génériques inutilisées — uniquement ce dont le domaine a besoin
- Le repository gère un seul aggregate root
- Egyptian braces partout
