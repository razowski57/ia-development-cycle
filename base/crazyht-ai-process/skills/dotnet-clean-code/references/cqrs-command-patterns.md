# Patterns — Command + Handler

## Command

```csharp
namespace {Domain}.Applications.Commands.{Feature};

/// <summary>
/// Commande pour {description de l'action}.
/// </summary>
public sealed record {Action}{Entity}Command(
  {Entity}Id {Entity}Id,
  UserId OperatorId,
  string Name,
  string? Description
): ICommand<{ReturnType}>;
```

### Conventions Command
- `sealed record` implémentant `ICommand<T>`
- Le retour est souvent `Unit` (pas de valeur) ou `{Entity}Id` (création)
- Les identifiants sont des StronglyTypedIds
- Les propriétés optionnelles sont nullable (`?`)
- Pas de logique dans le record
- Pas d'espace avant `:` d'héritage

## Command Handler (primary constructor)

```csharp
namespace {Domain}.Applications.Commands.{Feature};

/// <summary>
/// Traite <see cref="{Action}{Entity}Command"/>.
/// </summary>
internal sealed class {Action}{Entity}CommandHandler(
  I{Entity}Repository repository,
  ILogger<{Action}{Entity}CommandHandler> logger)
  : IRequestHandler<{Action}{Entity}Command, Result<{ReturnType}>> {

  private readonly I{Entity}Repository _Repository = repository
    ?? throw new ArgumentNullException(nameof(repository));
  private readonly ILogger<{Action}{Entity}CommandHandler> _Logger = logger
    ?? throw new ArgumentNullException(nameof(logger));

  public async Task<Result<{ReturnType}>> HandleAsync(
    {Action}{Entity}Command request,
    CancellationToken cancellationToken = default) {

    ArgumentNullException.ThrowIfNull(request);

    // Note : le logging start/complete/fail est géré par le LoggingDecorator
    // du pipeline Mediator. Les handlers ne loguent que les informations
    // spécifiques au domaine (via ILoggerExtensions source-generated).

    // 1. Charger l'entité si nécessaire
    var entity = await _Repository
      .GetByIdAsync(request.{Entity}Id, cancellationToken)
      .ConfigureAwait(false);

    if (entity is null) {
      return Result.Failure<{ReturnType}>(
        ResultError.NotFound($"{Entity} {request.{Entity}Id} non trouvé."));
    }

    // 2. Exécuter la logique métier
    entity.{Action}(/* params */);

    // 3. Log domain-specific (optionnel — uniquement pour les actions métier significatives)
    _Logger.Log{Action}{Entity}Completed(request.{Entity}Id);

    // 4. Persister
    await _Repository
      .SaveChangesAsync(cancellationToken)
      .ConfigureAwait(false);

    return Result.Success(entity.Id);
  }
}
```

## Command de création

```csharp
  public async Task<Result<{Entity}Id>> HandleAsync(
    Create{Entity}Command request,
    CancellationToken cancellationToken = default) {

    ArgumentNullException.ThrowIfNull(request);

    var entity = new {Entity} {
      Id = {Entity}Id.New(),
      Name = request.Name,
      Description = request.Description
    };

    await _Repository
      .AddAsync(entity, cancellationToken)
      .ConfigureAwait(false);

    await _Repository
      .SaveChangesAsync(cancellationToken)
      .ConfigureAwait(false);

    return Result.Success(entity.Id);
  }
```

## Règles

- **Primary constructor** C# 12 pour les handlers
- `internal sealed class`
- Field initializers avec `?? throw new ArgumentNullException(nameof(param))`
- `HandleAsync` : `ArgumentNullException.ThrowIfNull(request)` en premier
- Retour : toujours `Result<T>`, jamais de throw pour les erreurs métier
- `ConfigureAwait(false)` sur TOUS les await
- `CancellationToken` propagé à TOUS les appels async
- Champs privés en `_PascalCase`
- Egyptian braces : `{` sur la même ligne
