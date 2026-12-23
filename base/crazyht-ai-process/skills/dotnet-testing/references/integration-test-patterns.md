# Patterns — Tests d'intégration (Repository + DB)

## Fixture avec Testcontainers

```csharp
namespace {Domain}.Integration.Tests;

public class {Domain}DatabaseFixture: IAsyncLifetime {
  private readonly PostgreSqlContainer _Container;

  public {Domain}DbContext Context { get; private set; } = null!;

  public {Domain}DatabaseFixture() {
    _Container = new PostgreSqlBuilder()
      .WithImage("postgres:16-alpine")
      .Build();
  }

  public async Task InitializeAsync() {
    await _Container.StartAsync()
      .ConfigureAwait(false);

    var options = new DbContextOptionsBuilder<{Domain}DbContext>()
      .UseNpgsql(_Container.GetConnectionString())
      .Options;

    Context = new {Domain}DbContext(options);

    await Context.Database
      .EnsureCreatedAsync()
      .ConfigureAwait(false);
  }

  public async Task DisposeAsync() {
    await Context.DisposeAsync()
      .ConfigureAwait(false);

    await _Container.DisposeAsync()
      .ConfigureAwait(false);
  }
}
```

## Collection pour partager la fixture

```csharp
[CollectionDefinition("{Domain}Database")]
public class {Domain}DatabaseCollection
  : ICollectionFixture<{Domain}DatabaseFixture> {
}
```

## Test de repository

```csharp
namespace {Domain}.Integration.Tests.Repositories;

[Collection("{Domain}Database")]
public class {Entity}RepositoryTests {
  private readonly {Domain}DbContext _Context;
  private readonly {Entity}Repository _Repository;

  public {Entity}RepositoryTests({Domain}DatabaseFixture fixture) {
    _Context = fixture.Context;
    _Repository = new {Entity}Repository(
      _Context,
      Substitute.For<IEntityFilteringService>(),
      Substitute.For<IEntitySortingService>());
  }


  [Fact]
  public async Task GetByIdAsync_WhenEntityExists_ShouldReturnEntity() {
    // Arrange
    var entity = new {Entity} {
      Id = {Entity}Id.New(),
      Name = "Entité de test intégration"
    };

    await _Context.{Entities}
      .AddAsync(entity)
      .ConfigureAwait(false);

    await _Context
      .SaveChangesAsync()
      .ConfigureAwait(false);

    // Act
    var result = await _Repository
      .GetByIdAsync(entity.Id, CancellationToken.None)
      .ConfigureAwait(false);

    // Assert
    Assert.NotNull(result);
    Assert.Equal(entity.Id, result.Id);
    Assert.Equal("Entité de test intégration", result.Name);
  }

  [Fact]
  public async Task GetByIdAsync_WhenEntityNotExists_ShouldReturnNull() {
    // Arrange
    var nonExistentId = {Entity}Id.New();

    // Act
    var result = await _Repository
      .GetByIdAsync(nonExistentId, CancellationToken.None)
      .ConfigureAwait(false);

    // Assert
    Assert.Null(result);
  }



  [Fact]
  public async Task AddAsync_WithValidEntity_ShouldPersist() {
    // Arrange
    var entity = new {Entity} {
      Id = {Entity}Id.New(),
      Name = "Nouvelle entité"
    };

    // Act
    await _Repository
      .AddAsync(entity, CancellationToken.None)
      .ConfigureAwait(false);

    await _Repository
      .SaveChangesAsync(CancellationToken.None)
      .ConfigureAwait(false);

    // Assert
    var persisted = await _Context.{Entities}
      .FindAsync(entity.Id)
      .ConfigureAwait(false);

    Assert.NotNull(persisted);
    Assert.Equal("Nouvelle entité", persisted.Name);
  }

}
```

## Règles

- Testcontainers PostgreSQL pour une DB réelle (pas InMemory)
- `ICollectionFixture` pour partager le container entre les tests
- Chaque test crée ses propres données (pas de dépendance entre tests)
- `EnsureCreatedAsync()` pour créer le schéma depuis le modèle
- `null!` accepté pour le DbContext dans la fixture (initialisé dans `InitializeAsync`)
- Egyptian braces, 2 espaces
