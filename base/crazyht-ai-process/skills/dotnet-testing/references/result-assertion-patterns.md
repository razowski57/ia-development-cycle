# Patterns — Assertions sur Result\<T\>

Les handlers retournent `Result<T>`. Voici les patterns d'assertion standard.

## Success

```csharp
Assert.True(result.IsSuccess);
Assert.NotNull(result.Value);
Assert.Equal(expected, result.Value.Name);
```

## Failure

```csharp
Assert.True(result.IsFailure);
Assert.Equal("NOT_FOUND", result.Error.Code);
```

## Validation failure

```csharp
Assert.True(result.IsFailure);
Assert.Equal("VALIDATION_FAILED", result.Error.Code);
Assert.Contains(result.Error.ValidationErrors, e => e.PropertyName == "Email");
```

## Règles

- Toujours verifier `IsSuccess` ou `IsFailure` avant d'acceder a `Value` ou `Error`
- Verifier le `Error.Code` pour les cas d'echec
- Pour les erreurs de validation, verifier aussi `ValidationErrors` avec `Assert.Contains`
