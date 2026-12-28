# Patterns — XML Documentation

## Documentation de classe

```csharp
/// <summary>
/// Brief one-line description of what this class does.
/// </summary>
/// <typeparam name="T">Description of generic type parameter.</typeparam>
/// <remarks>
/// <para>
/// Detailed explanation of the class purpose, patterns used,
/// and how it fits into the broader system.
/// </para>
/// <para>
/// Key responsibilities:
/// <list type="bullet">
///   <item><description>First responsibility</description></item>
///   <item><description>Second responsibility</description></item>
/// </list>
/// </para>
/// </remarks>
/// <example>
/// <code>
/// var validator = new UpsertCurrentUserCommandValidator();
/// var command = new UpsertCurrentUserCommand {
///   UserId = Guid.NewGuid(),
///   Email = "user@example.com",
///   FirstName = "Jean",
///   LastName = "Dupont"
/// };
/// var result = validator.Validate(command);
/// </code>
/// </example>
public sealed class ExampleClass<T> {
```

## Documentation de méthode

```csharp
/// <summary>
/// Brief description of what the method does.
/// </summary>
/// <param name="request">Description and constraints.</param>
/// <param name="cancellationToken">Token to cancel the operation.</param>
/// <returns>
/// <see cref="Result{T}"/> containing the entity on success,
/// or a <see cref="ResultError"/> with <see cref="ErrorType.NotFound"/>
/// if not found.
/// </returns>
/// <exception cref="ArgumentNullException">
/// When <paramref name="request"/> is <see langword="null"/>.
/// </exception>
public async Task<Result<EntityResponse>> HandleAsync(
  GetEntityQuery request,
  CancellationToken cancellationToken = default) {
```

## Documentation de propriété

```csharp
/// <summary>
/// Gets the <see cref="User"/> who created this review.
/// </summary>
/// <remarks>
/// Navigation property — loaded via <c>Include()</c> in the repository.
/// </remarks>
public User? CreatedBy { get; init; }
```

## Documentation d'interface

```csharp
/// <summary>
/// Defines the contract for <see cref="Campaign"/> persistence operations.
/// </summary>
/// <remarks>
/// <para>
/// Implementations must:
/// <list type="bullet">
///   <item><description>Use <c>AsNoTracking()</c> for read queries</description></item>
///   <item><description>Use <c>ConfigureAwait(false)</c> on all async calls</description></item>
///   <item><description>Validate parameters with <c>ArgumentNullException.ThrowIfNull</c></description></item>
/// </list>
/// </para>
/// </remarks>
public interface ICampaignRepository {
```

## Règles

- **Obligatoire** : tous les membres `public` et `protected`
- `<summary>` : une phrase, commence par un verbe (Gets, Creates, Validates...)
- `<remarks>` : détails d'architecture, comportement, thread-safety
- `<example><code>` : code compilable et réaliste
- `<see cref=""/>` : référence croisée vers les types liés
- `<exception cref="">` : chaque exception documentée avec sa condition
- `<list type="bullet">` pour les listes dans les remarks
