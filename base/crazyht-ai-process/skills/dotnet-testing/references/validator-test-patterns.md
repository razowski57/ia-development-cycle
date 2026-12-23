# Patterns — Tests de Validators

## Structure type

Utiliser `ValidationContext.Empty()` pour les tests de validators stateless.

```csharp
public class {Action}{Entity}CommandValidatorTests {
  private readonly {Action}{Entity}CommandValidator _Validator = new();

  [Fact]
  public void Validate_WhenEmailIsEmpty_ShouldReturnError() {
    // Arrange
    var command = new UpsertCurrentUserCommand { Email = "" };

    // Act
    var result = _Validator.Validate(command);

    // Assert
    Assert.False(result.IsValid);
    Assert.Contains(result.Errors, e => e.PropertyName == nameof(command.Email));
  }

  [Fact]
  public void Validate_WhenAllFieldsValid_ShouldReturnSuccess() {
    // Arrange
    var command = new UpsertCurrentUserCommand {
      Email = "valid@email.com",
      Name = "Test User"
    };

    // Act
    var result = _Validator.Validate(command);

    // Assert
    Assert.True(result.IsValid);
    Assert.Empty(result.Errors);
  }
}
```

## Tests paramétrés pour validators

```csharp
[Theory]
[InlineData("", false)]
[InlineData("valid@email.com", true)]
[InlineData(null, false)]
public void Validate_Email_ShouldReturnExpectedResult(string? email, bool expected) {
  // Arrange
  var command = new UpsertCurrentUserCommand { Email = email };

  // Act
  var result = _Validator.Validate(command);

  // Assert
  Assert.Equal(expected, result.IsValid);
}
```

## Règles

- Instancier le validator en champ `private readonly`
- Tester chaque regle de validation individuellement
- Tester le happy path (toutes les valeurs valides)
- Tester les cas limites : null, vide, espaces, valeurs extremes
- Utiliser `[Theory]` quand 3+ cas similaires sur un meme champ
- Verifier `PropertyName` dans les erreurs pour confirmer quel champ echoue
