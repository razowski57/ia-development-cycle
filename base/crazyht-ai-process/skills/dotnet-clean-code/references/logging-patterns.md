# Patterns — Logging (LoggerMessage Source-Generated)

## Principe

**NE PAS utiliser** `_Logger.LogDebug(...)` ou `_Logger.LogWarning(...)` directement.
Utiliser des extensions de logging **source-generated** avec `[LoggerMessage]` attribute pour la performance.

## Event ID Enum par module

```csharp
namespace {Domain}.Infrastructure.Logging;

/// <summary>
/// Centralized event IDs for {Domain} logging.
/// </summary>
internal enum LogEventId {
  // Entity queries (1xx)
  EntityQueryStarted = 100,
  EntityQueryCompleted = 101,
  EntityQueryCancelled = 102,
  EntityQueryError = 103,

  // Workflows (2xx)
  WorkflowStarted = 200,
  WorkflowCompleted = 201,
  WorkflowFailed = 202,
}
```

## Extension de logging par module

```csharp
namespace {Domain}.Infrastructure.Logging;

/// <summary>
/// High-performance logging extensions for {Domain} operations.
/// </summary>
internal static partial class ILoggerExtensions {
  [LoggerMessage(
    EventId = (int)LogEventId.EntityQueryStarted,
    Level = LogLevel.Information,
    Message = "Starting query for {EntityName}")]
  public static partial void LogEntityQueryStarted(
    this ILogger logger,
    string entityName);

  [LoggerMessage(
    EventId = (int)LogEventId.EntityQueryCompleted,
    Level = LogLevel.Information,
    Message = "Query for {EntityName} completed: {Count} results, {TotalFiltered} filtered")]
  public static partial void LogEntityQueryCompleted(
    this ILogger logger,
    string entityName,
    int count,
    int totalFiltered);

  [LoggerMessage(
    EventId = (int)LogEventId.EntityQueryCancelled,
    Level = LogLevel.Warning,
    Message = "Query for {EntityName} was cancelled")]
  public static partial void LogEntityQueryCancelled(
    this ILogger logger,
    string entityName);

  [LoggerMessage(
    EventId = (int)LogEventId.EntityQueryError,
    Level = LogLevel.Error,
    Message = "Query for {EntityName} failed")]
  public static partial void LogEntityQueryError(
    this ILogger logger,
    string entityName,
    Exception exception);
}
```

## Utilisation dans un repository

```csharp
public async Task<IReadOnlyList<Entity>> ListAsync(
  ListRequest request,
  ILogger logger,
  CancellationToken cancellationToken = default) {

  try {
    logger.LogEntityQueryStarted(nameof(Entity));

    var query = _Context.Entities
      .AsNoTracking()
      .AsSplitQuery();
    query = _EntityFilteringService.Apply(query, request);
    query = _EntitySortingService.Apply(query, request);

    var result = await query
      .ToListAsync(cancellationToken)
      .ConfigureAwait(false);

    logger.LogEntityQueryCompleted(
      nameof(Entity), result.Count, result.Count);

    return result;
  } catch (OperationCanceledException) {
    logger.LogEntityQueryCancelled(nameof(Entity));
    throw;
  } catch (Exception exception) {
    logger.LogEntityQueryError(nameof(Entity), exception);
    throw;
  }
}
```

## Conventions

- 1 enum `LogEventId` par module dans `{Domain}.Infrastructure/Logging/`
- 1 classe `ILoggerExtensions` par module (peut être split en partial files par feature)
- `internal static partial class` (source-generated)
- Event IDs via enum cast : `EventId = (int)LogEventId.EnumValue`
- Nommage : `Log{Action}{Entity}` (ex: `LogEntityQueryStarted`)
- Message templates avec placeholders nommés `{PascalCase}`
- `Level` explicite dans l'attribut
- L'exception est le **dernier paramètre**, nommée `exception` (pas `ex`)
