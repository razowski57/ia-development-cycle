# Patterns — Mocking avec NSubstitute

## Creation de mocks

```csharp
var repository = Substitute.For<I{Entity}Repository>();
var logger = Substitute.For<ILogger<MyHandler>>();
```

- `Substitute.For<T>()` pour creer un mock d'interface
- `Substitute.For<T>(constructorArgs)` si le type a un constructeur parametre

## Configuration des retours

```csharp
repository
  .GetByIdAsync(Arg.Any<{Entity}Id>(), Arg.Any<CancellationToken>())
  .Returns(entity);

repository
  .GetByIdAsync(specificId, Arg.Any<CancellationToken>())
  .Returns(({Entity}?)null);
```

- `.Returns()` pour configurer un retour specifique
- `.ReturnsForAnyArgs()` pour retourner la meme valeur quel que soit l'argument

## Matchers d'arguments

- `Arg.Any<T>()` — accepte n'importe quelle valeur du type T
- `Arg.Is<T>(predicate)` — accepte une valeur qui satisfait le predicat

```csharp
await _Repository
  .Received(1)
  .AddAsync(
    Arg.Is<{Entity}>(e => e.Name == "Nouvelle campagne"),
    Arg.Any<CancellationToken>())
  .ConfigureAwait(false);
```

## Verification d'appels

```csharp
// Verifier qu'une methode a ete appelee exactement 1 fois
await _Repository
  .Received(1)
  .SaveChangesAsync(Arg.Any<CancellationToken>())
  .ConfigureAwait(false);

// Verifier qu'une methode n'a PAS ete appelee
await _Repository
  .DidNotReceive()
  .SaveChangesAsync(Arg.Any<CancellationToken>())
  .ConfigureAwait(false);
```

## Callbacks et ordre

- `.When(...).Do(...)` pour executer un callback quand une methode est appelee
- `Received.InOrder(() => { ... })` pour verifier l'ordre des appels

## Règles

- Creer les mocks dans le constructeur de la classe de test
- Chaque test configure uniquement les mocks dont il a besoin
- Préférer `Arg.Any<T>()` sauf quand la valeur exacte est importante
- Toujours verifier `.Received()` / `.DidNotReceive()` pour les effets de bord (save, delete)
- `ConfigureAwait(false)` meme sur les appels de verification
