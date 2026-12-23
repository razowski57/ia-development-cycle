# Patterns — Validator

## Validator avec builder fluent (expression-bodied constructor)

```csharp
namespace {Domain}.Applications.Validators.{Feature};

/// <summary>
/// Validates <see cref="Create{Entity}Command"/> before handler execution.
/// </summary>
/// <remarks>
/// Registered as <c>Singleton</c> — validators are stateless and immutable.
/// </remarks>
public sealed class Create{Entity}CommandValidator
  : Validator<Create{Entity}Command> {
  private const int NameMaxLength = 200;

  public Create{Entity}CommandValidator() =>
    this
      .Required(c => c.Name)
      .StringLength(c => c.Name, maxLength: NameMaxLength)
      .Must(
        c => c.StartDate < c.EndDate,
        "INVALID_RANGE",
        "La date de fin doit être postérieure à la date de début.",
        nameof(Create{Entity}Command.EndDate));
}
```

## Validator avec règle async (injection DI)

```csharp
/// <summary>
/// Validates <see cref="Create{Entity}Command"/> with async uniqueness check.
/// </summary>
public sealed class Create{Entity}CommandValidator: Validator<Create{Entity}Command> {
  public Create{Entity}CommandValidator(
    I{Entity}Repository repository) {

    ArgumentNullException.ThrowIfNull(repository);

    this
      .Required(c => c.Name)
      .StringLength(c => c.Name, maxLength: NameMaxLength)
      .MustAsync(
        async (command, ct) => {
          var exists = await repository
            .ExistsByNameAsync(command.Name, ct)
            .ConfigureAwait(false);
          return !exists;
        },
        "DUPLICATE",
        "Ce nom existe déjà.",
        nameof(Create{Entity}Command.Name));
  }
}
```

## Validator de query

```csharp
/// <summary>
/// Validates <see cref="GetUserByIdQuery"/> input.
/// </summary>
public sealed class GetUserByIdQueryValidator
  : Validator<GetUserByIdQuery> {

  public GetUserByIdQueryValidator() =>
    this.Must(
      q => q.UserId != Guid.Empty,
      "REQUIRED",
      "UserId must not be empty.",
      nameof(GetUserByIdQuery.UserId));
}
```

## Enregistrement DI

```csharp
// Validators SANS dépendances → Singleton (stateless, immutables)
services
  .AddSingleton<
    IValidator<Create{Entity}Command>,
    Create{Entity}CommandValidator>();
services
  .AddSingleton<
    IValidator<GetUserByIdQuery>,
    GetUserByIdQueryValidator>();

// Validators AVEC dépendances scoped (ex: repository) → Scoped
// ⚠️ NE PAS utiliser Singleton si le validator injecte un service Scoped
services
  .AddScoped<
    IValidator<Create{Entity}Command>,
    Create{Entity}CommandValidator>();
```

## Builder extensions disponibles

| Extension | Usage | Exemple |
|-----------|-------|---------|
| `.Required(expr)` | Champ non null/vide | `.Required(c => c.Name)` |
| `.Email(expr)` | Format email valide | `.Email(c => c.Email)` |
| `.StringLength(expr, max)` | Longueur max | `.StringLength(c => c.Name, maxLength: 100)` |
| `.Must(predicate, code, msg, prop)` | Règle custom sync | `.Must(c => c.Age > 0, "INVALID", "...", "Age")` |
| `.MustAsync(predicate, code, msg, prop)` | Règle custom async | `.MustAsync(async (c, ct) => ..., "DUPLICATE", "...", "Name")` |

## Règles

- `public sealed class` dans `Validators/{Feature}/`
- **Expression-bodied constructor** pour les validators sans DI (chaîne fluente)
- Constructeur classique avec body pour les validators avec injection (async rules)
- **Singleton** si le validator n'a pas de dépendances DI (stateless)
- **Scoped** si le validator injecte un service scoped (ex: repository) — ⚠️ Singleton + scoped dependency = runtime error
- Error codes en **UPPER_SNAKE_CASE** (`REQUIRED`, `TOO_LONG`, `INVALID_EMAIL`, `DUPLICATE`)
- Pas d'I/O dans les règles sync — utiliser `MustAsync` pour les lookups DB
- Egyptian braces partout

## Conventions détaillées (depuis SKILL.md)

### Structure complète avec exemple réel

```csharp
public sealed class UpsertCurrentUserCommandValidator
  : Validator<UpsertCurrentUserCommand> {
  private const int NameMaxLength = 100;
  private const int EmailMaxLength = 254;

  public UpsertCurrentUserCommandValidator() =>
    this
      .Must(
        c => c.UserId != Guid.Empty,
        "REQUIRED",
        "UserId must not be empty.",
        nameof(UpsertCurrentUserCommand.UserId))
      .Required(c => c.Email)
      .Email(c => c.Email)
      .StringLength(c => c.Email, maxLength: EmailMaxLength)
      .Required(c => c.FirstName)
      .StringLength(c => c.FirstName, maxLength: NameMaxLength)
      .Required(c => c.LastName)
      .StringLength(c => c.LastName, maxLength: NameMaxLength);
}
```

### Règles complémentaires

- **Constructeur expression-bodied** (`=>`) — fluent chain sur `this`, chaque règle sur sa propre ligne
- **Pas de primary constructor** sur les validators (contrairement aux handlers)
- **Error codes** en `UPPER_SNAKE_CASE` : `"REQUIRED"`, `"INVALID_FORMAT"`, `"ALREADY_EXISTS"`
- **Constantes** `private const int` pour les max lengths dans la classe
- **Folder** : `{Domain}.Applications/Validators/{Entity}/`
- **Nommage** : `{RequestName}Validator` (ex: `CreateCampaignCommandValidator`)

### Fluent builder methods (table complète)

| Méthode | Sync/Async | Usage |
|---------|-----------|-------|
| `.Required(expr)` | Sync | Null/empty check |
| `.Email(expr)` | Sync | Format email |
| `.StringLength(expr, min, max)` | Sync | Longueur chaîne |
| `.Range(expr, min, max)` | Sync | Valeur dans un intervalle |
| `.Must(predicate, code, msg, prop?)` | Sync | Règle custom synchrone |
| `.MustAsync(predicate, code, msg, prop?)` | Async | Règle custom async (I/O) |
| `.Unique(expr, existsCheck)` | Async | Unicité via DB |
| `.Custom(func)` / `.CustomAsync(func)` | Both | Validation complexe multi-erreurs |
| `.ValidateNested(expr)` | Both | Valide un objet imbriqué |
| `.ValidateEach(expr)` | Sync | Valide chaque élément d'une collection |

### DI lifetime

- **Singleton** — quand le validator est stateless (pas de dépendance injectée) : `AddSingleton<IValidator<T>, TValidator>()`
- **Scoped** — quand le validator a besoin de services DI (`.Unique()`, `.MustAsync()` avec accès DB) : `AddScoped<IValidator<T>, TValidator>()`
- **Assembly scan** : `services.AddValidators(assemblies)` enregistre en Scoped par défaut
