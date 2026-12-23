# Patterns — Tests de handlers CQRS (mocked)

## Structure type

```csharp
namespace {Domain}.Applications.Tests.Handlers.{Feature};

public class {Action}{Entity}CommandHandlerTests {
  private readonly I{Entity}Repository _Repository;
  private readonly ILogger<{Action}{Entity}CommandHandler> _Logger;
  private readonly {Action}{Entity}CommandHandler _Handler;

  public {Action}{Entity}CommandHandlerTests() {
    _Repository = Substitute.For<I{Entity}Repository>();
    _Logger = Substitute.For<ILogger<{Action}{Entity}CommandHandler>>();
    _Handler = new {Action}{Entity}CommandHandler(_Repository, _Logger);
  }


  [Fact]
  public async Task HandleAsync_WithValidCommand_ShouldReturnSuccess() {
    // Arrange
    var entityId = {Entity}Id.New();
    var entity = new {Entity} {
      Id = entityId,
      Name = "Campagne existante"
    };

    _Repository
      .GetByIdAsync(entityId, Arg.Any<CancellationToken>())
      .Returns(entity);

    var command = new {Action}{Entity}Command(
      {Entity}Id: entityId,
      OperatorId: UserId.New(),
      Name: "Nouveau nom");

    // Act
    var result = await _Handler
      .HandleAsync(command, CancellationToken.None)
      .ConfigureAwait(false);

    // Assert
    Assert.True(result.IsSuccess);
    await _Repository
      .Received(1)
      .SaveChangesAsync(Arg.Any<CancellationToken>())
      .ConfigureAwait(false);
  }



  [Fact]
  public async Task HandleAsync_WhenEntityNotFound_ShouldReturnNotFoundError() {
    // Arrange
    var entityId = {Entity}Id.New();

    _Repository
      .GetByIdAsync(entityId, Arg.Any<CancellationToken>())
      .Returns(({Entity}?)null);

    var command = new {Action}{Entity}Command(
      {Entity}Id: entityId,
      OperatorId: UserId.New(),
      Name: "Test");

    // Act
    var result = await _Handler
      .HandleAsync(command, CancellationToken.None)
      .ConfigureAwait(false);

    // Assert
    Assert.True(result.IsFailure);
    Assert.NotNull(result.Error);
    Assert.Equal(ErrorType.NotFound, result.Error.Type);
    await _Repository
      .DidNotReceive()
      .SaveChangesAsync(Arg.Any<CancellationToken>())
      .ConfigureAwait(false);
  }



  [Fact]
  public async Task HandleAsync_WithNullRequest_ShouldThrowArgumentNull() {
    // Act & Assert
    await Assert.ThrowsAsync<ArgumentNullException>(
      () => _Handler.HandleAsync(null!, CancellationToken.None))
      .ConfigureAwait(false);
  }

}
```

## Test de Command de création

```csharp
public class Create{Entity}CommandHandlerTests {
  private readonly I{Entity}Repository _Repository;
  private readonly ILogger<Create{Entity}CommandHandler> _Logger;
  private readonly Create{Entity}CommandHandler _Handler;

  public Create{Entity}CommandHandlerTests() {
    _Repository = Substitute.For<I{Entity}Repository>();
    _Logger = Substitute.For<ILogger<Create{Entity}CommandHandler>>();
    _Handler = new Create{Entity}CommandHandler(_Repository, _Logger);
  }

  [Fact]
  public async Task HandleAsync_WithValidCommand_ShouldCreateAndReturnId() {
    // Arrange
    var command = new Create{Entity}Command(
      Name: "Nouvelle campagne",
      Description: "Description de test");

    // Act
    var result = await _Handler
      .HandleAsync(command, CancellationToken.None)
      .ConfigureAwait(false);

    // Assert
    Assert.True(result.IsSuccess);
    Assert.NotEqual({Entity}Id.Empty, result.Value);

    await _Repository
      .Received(1)
      .AddAsync(
        Arg.Is<{Entity}>(e => e.Name == "Nouvelle campagne"),
        Arg.Any<CancellationToken>())
      .ConfigureAwait(false);

    await _Repository
      .Received(1)
      .SaveChangesAsync(Arg.Any<CancellationToken>())
      .ConfigureAwait(false);
  }
}
```

## Test de Query handler

```csharp
public class Get{Entity}QueryHandlerTests {
  private readonly I{Entity}Repository _Repository;
  private readonly ILogger<Get{Entity}QueryHandler> _Logger;
  private readonly Get{Entity}QueryHandler _Handler;

  public Get{Entity}QueryHandlerTests() {
    _Repository = Substitute.For<I{Entity}Repository>();
    _Logger = Substitute.For<ILogger<Get{Entity}QueryHandler>>();
    _Handler = new Get{Entity}QueryHandler(_Repository, _Logger);
  }

  [Fact]
  public async Task HandleAsync_WhenEntityExists_ShouldReturnMappedResponse() {
    // Arrange
    var entityId = {Entity}Id.New();
    var entity = new {Entity} {
      Id = entityId,
      Name = "Campagne de test"
    };

    _Repository
      .GetByIdAsync(entityId, Arg.Any<CancellationToken>())
      .Returns(entity);

    var query = new Get{Entity}Query(entityId);

    // Act
    var result = await _Handler
      .HandleAsync(query, CancellationToken.None)
      .ConfigureAwait(false);

    // Assert
    Assert.True(result.IsSuccess);
    Assert.Equal(entityId, result.Value.Id);
    Assert.Equal("Campagne de test", result.Value.Name);
  }
}
```

## Règles

- Le handler est instancié dans le constructeur avec ses mocks
- Chaque test configure uniquement les mocks dont il a besoin
- Vérifier les appels au repository (`.Received()` / `.DidNotReceive()`)
- Tester : happy path, entité non trouvée, argument null, erreurs métier
- `ConfigureAwait(false)` même dans les tests
- `CancellationToken.None` pour les appels
- Egyptian braces, 2 espaces
