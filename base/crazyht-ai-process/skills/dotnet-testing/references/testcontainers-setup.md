# Patterns — Testcontainers et Commons.Testing

## Setup Testcontainers pour tests d'integration

```csharp
public class {Entity}RepositoryTests : IAsyncLifetime {
  private PostgreSqlContainer _Container = null!;
  private {Domain}DbContext _Context = null!;

  public async Task InitializeAsync() {
    _Container = new PostgreSqlBuilder()
      .WithImage("postgres:16-alpine")
      .Build();
    await _Container.StartAsync().ConfigureAwait(false);

    var options = new DbContextOptionsBuilder<{Domain}DbContext>()
      .UseNpgsql(_Container.GetConnectionString())
      .Options;
    _Context = new {Domain}DbContext(options);
    await _Context.Database.MigrateAsync().ConfigureAwait(false);
  }

  public async Task DisposeAsync() {
    await _Context.DisposeAsync().ConfigureAwait(false);
    await _Container.DisposeAsync().ConfigureAwait(false);
  }
}
```

## Règles Testcontainers

- `IAsyncLifetime` pour le setup/teardown async
- Container demarre par test class (isolation)
- `MigrateAsync()` pour appliquer les migrations
- Chaque test doit nettoyer ses donnees ou utiliser des transactions rollbackees
- `postgres:16-alpine` comme image par defaut
- `null!` accepte pour les champs initialises dans `InitializeAsync`

## Commons.Testing utilities

Le projet `Commons.Testing` fournit :

| Utilitaire | Usage |
|------------|-------|
| **`DeterministicGuid`** | Génère des GUIDs reproductibles à partir d'un seed pour des tests déterministes |
| **Builders** | Factory methods pour construire des objets de test complexes |
| **Fixtures** | Setup partage entre les tests d'un meme domaine |

### DeterministicGuid

```csharp
// Générer un ID reproductible à partir d'un code
var id = DeterministicGuid.FromCode("MR");

// Générer un ID reproductible avec namespace + code
var id = DeterministicGuid.FromNamespace("Country", "FRA");

// Utile pour les tests — IDs stables et prédictibles
var civilityId = DeterministicGuid.FromCode("MR");
var countryId = DeterministicGuid.FromNamespace("Country", "France");
```
