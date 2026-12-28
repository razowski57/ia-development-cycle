# Patterns — Tests unitaires (entités, Value Objects, logique pure)

## Test d'entité

```csharp
namespace {Domain}.Domains.Tests.Entities;

public class {Entity}Tests {

  [Fact]
  public void Constructor_WithValidParameters_ShouldCreateEntity() {
    // Arrange
    var id = {Entity}Id.New();
    var name = "Campagne de test KYC";

    // Act
    var entity = new {Entity} {
      Id = id,
      Name = name
    };

    // Assert
    Assert.Equal(id, entity.Id);
    Assert.Equal(name, entity.Name);
  }



  [Fact]
  public void Validate_WhenStatusIsDraft_ShouldReturnSuccess() {
    // Arrange
    var entity = new {Entity} {
      Id = {Entity}Id.New(),
      Name = "Test",
      Status = StatusType.Draft
    };

    // Act
    var result = entity.Validate();

    // Assert
    Assert.True(result.IsSuccess);
    Assert.Equal(StatusType.Validated, entity.Status);
  }

  [Fact]
  public void Validate_WhenStatusIsNotDraft_ShouldReturnFailure() {
    // Arrange
    var entity = new {Entity} {
      Id = {Entity}Id.New(),
      Name = "Test",
      Status = StatusType.Validated
    };

    // Act
    var result = entity.Validate();

    // Assert
    Assert.True(result.IsFailure);
    Assert.NotNull(result.Error);
    Assert.Equal(ErrorType.Validation, result.Error.Type);
  }

}
```

## Test de StronglyTypedId

```csharp
namespace {Domain}.Domains.Tests.Entities.Ids;

public class {Entity}IdTests {
  [Fact]
  public void New_ShouldCreateUniqueId() {
    // Act
    var id1 = {Entity}Id.New();
    var id2 = {Entity}Id.New();

    // Assert
    Assert.NotEqual(id1, id2);
    Assert.NotEqual(Guid.Empty, id1.Value);
  }

  [Fact]
  public void Empty_ShouldReturnEmptyGuid() {
    // Act
    var id = {Entity}Id.Empty;

    // Assert
    Assert.Equal(Guid.Empty, id.Value);
  }

  [Fact]
  public void Equals_WithSameValue_ShouldReturnTrue() {
    // Arrange
    var guid = Guid.NewGuid();
    var id1 = new {Entity}Id(guid);
    var id2 = new {Entity}Id(guid);

    // Assert
    Assert.Equal(id1, id2);
  }

  [Fact]
  public void TryParse_WithValidString_ShouldSucceed() {
    // Arrange
    var original = {Entity}Id.New();
    var stringValue = original.ToString();

    // Act
    var success = {Entity}Id.TryParse(stringValue, null, out var parsed);

    // Assert
    Assert.True(success);
    Assert.Equal(original, parsed);
  }
}
```

## Test de Value Object

```csharp
public class {ValueObject}Tests {
  [Fact]
  public void Create_WithValidData_ShouldReturnSuccess() {
    // Act
    var result = {ValueObject}.Create("valeur1", "valeur2");

    // Assert
    Assert.True(result.IsSuccess);
    Assert.Equal("valeur1", result.Value.Field1);
  }

  [Fact]
  public void Create_WithEmptyField_ShouldReturnValidationError() {
    // Act
    var result = {ValueObject}.Create("", "valeur2");

    // Assert
    Assert.True(result.IsFailure);
    Assert.NotNull(result.Error);
    Assert.Equal(ErrorType.Validation, result.Error.Type);
  }

  [Fact]
  public void Equals_WithSameValues_ShouldReturnTrue() {
    // Arrange
    var vo1 = new {ValueObject}("a", "b");
    var vo2 = new {ValueObject}("a", "b");

    // Assert
    Assert.Equal(vo1, vo2);
  }
}
```

## Test avec Theory (paramétré)

```csharp
[Theory]
[InlineData(null)]
[InlineData("")]
[InlineData("   ")]
public void Create_WithInvalidName_ShouldReturnFailure(string? name) {
  // Act — Create accepte string? pour pouvoir tester null
  var result = {Entity}.Create(name);

  // Assert
  Assert.True(result.IsFailure);
}

[Theory]
[InlineData(1, true)]
[InlineData(0, false)]
[InlineData(-1, false)]
public void IsValid_WithVariousValues_ShouldReturnExpected(
  int value, bool expected) {
  // Act
  var result = SomeLogic.IsValid(value);

  // Assert
  Assert.Equal(expected, result);
}
```

## Tests paramétrés avancés

Préférer `[Theory]` quand il y a 3+ cas similaires. Garder `[Fact]` pour les tests avec setup/assertion complexes.

```csharp
[Theory]
[InlineData(0, false)]    // empty Guid
[InlineData(1, true)]     // valid Id
public void IsValid_WithVariousIds_ShouldValidateCorrectly(int seed, bool expected) {
  // Arrange
  var id = seed == 0 ? Guid.Empty : DeterministicGuid.FromCode(seed.ToString());
  var query = new GetUserByIdQuery(id);

  // Act
  var result = _Validator.Validate(query);

  // Assert
  Assert.Equal(expected, result.IsValid);
}
```

## Découpage des classes de test volumineuses

Quand une classe de test devient trop grande, la découper en `partial class` par sujet de test :

```
{Entity}Tests.cs                    → classe partial + tests de base (construction, propriétés)
{Entity}Tests.Validate.cs           → tests de validation
{Entity}Tests.BusinessLogic.cs      → tests de logique métier
```

```csharp
// {Entity}Tests.cs
public partial class {Entity}Tests {
  [Fact]
  public void Constructor_WithValidParams_ShouldCreate() { ... }
}

// {Entity}Tests.Validate.cs
public partial class {Entity}Tests {
  [Fact]
  public void Validate_WhenNameIsEmpty_ShouldFail() { ... }
}
```

**Ne pas utiliser `#region`** — préférer le découpage en fichiers partial.

## Données de test

- Valeurs explicites et significatives (pas de `"test"`, `"abc"`, `123`)
- `const` pour les valeurs de test quand c'est possible
- Factory methods ou builders pour les objets complexes
- `DeterministicGuid` pour des IDs reproductibles dans les tests
- **Nested test data** : `private sealed class TestModel` pour les modeles de test locaux

```csharp
private sealed class TestModel {
  public required string Name { get; init; }
  public required string Email { get; init; }
}
```

## Règles

- 1 classe de test par classe testée (fichier `{ClasseTested}Tests.cs`)
- Si la classe grossit, découper en fichiers `partial class` par sujet de test (`{ClasseTested}Tests.{Topic}.cs`, ex: `Validate`, `BusinessLogic`)
- Noms de variables significatifs (pas `x`, `test1`)
- Tester le happy path ET les cas d'erreur
- Tester les cas limites (null, vide, bornes)
- Egyptian braces partout, 2 espaces d'indentation
