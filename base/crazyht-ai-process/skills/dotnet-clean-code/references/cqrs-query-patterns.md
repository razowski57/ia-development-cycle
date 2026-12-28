# Patterns — Query + Handler

## Query simple (get by id)

```csharp
namespace {Domain}.Applications.Queries.{Feature};

/// <summary>
/// Récupère un(e) {Entity} par son identifiant.
/// </summary>
public sealed record Get{Entity}Query(
  {Entity}Id {Entity}Id
): IQuery<{Entity}Response>;
```

## Query de liste (avec pagination/filtrage)

```csharp
namespace {Domain}.Applications.Queries.{Feature};

/// <summary>
/// Liste les {Entity} avec filtrage et pagination.
/// </summary>
public sealed record List{Entity}Query(
  ListRequest Request
): IQuery<IReadOnlyList<{Entity}SummaryResponse>>;
```

## Query de comptage

```csharp
namespace {Domain}.Applications.Queries.{Feature};

/// <summary>
/// Compte les {Entity} selon les critères de filtrage.
/// </summary>
public sealed record Count{Entity}Query(
  ListRequest Request
): IQuery<int>;
```

## Query Handler (get by id)

```csharp
namespace {Domain}.Applications.Queries.{Feature};

/// <summary>
/// Traite <see cref="Get{Entity}Query"/>.
/// </summary>
internal sealed class Get{Entity}QueryHandler(
  I{Entity}Repository repository,
  ILogger<Get{Entity}QueryHandler> logger)
  : IRequestHandler<Get{Entity}Query, Result<{Entity}Response>> {

  private readonly I{Entity}Repository _Repository = repository
    ?? throw new ArgumentNullException(nameof(repository));
  private readonly ILogger<Get{Entity}QueryHandler> _Logger = logger
    ?? throw new ArgumentNullException(nameof(logger));

  public async Task<Result<{Entity}Response>> HandleAsync(
    Get{Entity}Query request,
    CancellationToken cancellationToken = default) {

    ArgumentNullException.ThrowIfNull(request);

    // Note : le logging start/complete/fail est géré par le LoggingDecorator
    // du pipeline Mediator. Les handlers ne loguent que les informations
    // spécifiques au domaine (via ILoggerExtensions source-generated).

    var entity = await _Repository
      .GetByIdAsync(request.{Entity}Id, cancellationToken)
      .ConfigureAwait(false);

    if (entity is null) {
      return Result.Failure<{Entity}Response>(
        ResultError.NotFound($"{Entity} {request.{Entity}Id} non trouvé."));
    }

    // Log domain-specific conditionnel (optionnel — pour les queries coûteuses)
    if (_Logger.IsEnabled(LogLevel.Debug)) {
      _Logger.LogGet{Entity}Loaded(request.{Entity}Id);
    }

    var response = new {Entity}Response {
      Id = entity.Id,
      Name = entity.Name,
    };

    return Result.Success(response);
  }
}
```

## Query Handler (list avec filtrage)

```csharp
internal sealed class List{Entity}QueryHandler(
  I{Entity}Repository repository,
  ILogger<List{Entity}QueryHandler> logger)
  : IRequestHandler<List{Entity}Query, Result<IReadOnlyList<{Entity}SummaryResponse>>> {

  private readonly I{Entity}Repository _Repository = repository
    ?? throw new ArgumentNullException(nameof(repository));
  private readonly ILogger<List{Entity}QueryHandler> _Logger = logger
    ?? throw new ArgumentNullException(nameof(logger));

  public async Task<Result<IReadOnlyList<{Entity}SummaryResponse>>> HandleAsync(
    List{Entity}Query request,
    CancellationToken cancellationToken = default) {

    ArgumentNullException.ThrowIfNull(request);

    var entities = await _Repository
      .ListAsync(request.Request, _Logger, cancellationToken)
      .ConfigureAwait(false);

    var response = entities
      .Select(e => new {Entity}SummaryResponse {
        Id = e.Id,
        Name = e.Name,
      })
      .ToList();

    return Result.Success<IReadOnlyList<{Entity}SummaryResponse>>(response);
  }
}
```

## DTOs de réponse

```csharp
namespace {Domain}.Applications.Dtos.{Feature};

/// <summary>
/// Réponse détaillée pour un(e) {Entity}.
/// </summary>
public sealed record {Entity}Response {
  /// <summary>Identifiant.</summary>
  public required {Entity}Id Id { get; init; }

  /// <summary>Nom.</summary>
  public required string Name { get; init; }
}

/// <summary>
/// Réponse résumée pour les listes de {Entity}.
/// </summary>
public sealed record {Entity}SummaryResponse {
  /// <summary>Identifiant.</summary>
  public required {Entity}Id Id { get; init; }

  /// <summary>Nom.</summary>
  public required string Name { get; init; }
}
```

## Règles

- Les queries ne modifient JAMAIS l'état
- Le repository utilise `AsNoTracking()` pour les lectures
- Le mapping entité → DTO se fait dans le handler (pas d'AutoMapper)
- Les DTOs sont des `record` avec `required` sur les propriétés obligatoires
- Primary constructors C# 12 pour les handlers
- Egyptian braces partout
