---
name: dotnet-testing
description: Générer des tests .NET propres et structurés (unitaires, intégration, e2e) suivant les conventions xUnit, NSubstitute et Testcontainers. Utilise ce skill dès qu'un utilisateur veut écrire des tests, ajouter de la couverture, tester un handler, un repository, un endpoint, ou vérifier le comportement d'une entité. Se déclenche aussi pour "ajouter des tests", "tester", "couverture", "xUnit", "test unitaire", "test d'intégration".
---

# .NET Testing

Skill de génération de tests .NET conformes aux conventions de la stack.

## Stack de test

| Outil | Usage |
|-------|-------|
| **xUnit** | Framework de test |
| **NSubstitute** | Mocking / substitution |
| **FluentAssertions** | Non utilisé — on utilise `Assert.*` de xUnit |
| **Testcontainers.PostgreSQL** | Base de données réelle pour tests d'intégration |
| **Commons.Testing** | Utilitaires partagés (fixtures, builders) |

## Pyramide de tests

```
        /\
       / E2E \          Peu — parcours critiques uniquement
      /--------\
     /Integration\      Modéré — handlers + repository + DB
    /--------------\
   /  Unit tests    \   Beaucoup — entités, value objects, logique pure
  /------------------\
```

| Niveau | Quoi tester | Dépendances |
|--------|-------------|-------------|
| **Unit** | Entités, Value Objects, logique métier pure, validators | Aucune (ou NSubstitute) |
| **Integration** | Handlers complets, repositories avec DB | Testcontainers PostgreSQL |
| **E2E** | Endpoints HTTP bout-en-bout | WebApplicationFactory |

## Organisation des tests

Les dossiers de test **reflètent** la structure du code source. Pattern : `tests/{Domain}/{Domain}.{Layer}.Tests/`

| Projet | Contenu |
|--------|---------|
| `{Domain}.Domains.Tests/` | Tests unitaires entités |
| `{Domain}.Applications.Tests/` | Tests unitaires handlers (mocked) |
| `{Domain}.Integration.Tests/` | Tests intégration (DB réelle) |

### Classes de test volumineuses

Quand une classe de test devient trop grande, la découper en `partial class` par sujet de test :

```
{Entity}Tests.cs                    → partial class + tests de base
{Entity}Tests.Validate.cs           → partial class + tests validation
{Entity}Tests.BusinessLogic.cs      → partial class + tests logique métier
```

Convention : `{ClasseTested}Tests.{Topic}.cs` avec `partial class`.

**Ne pas utiliser `#region`** — préférer le découpage en fichiers partial.

## Conventions de nommage

| Élément | Convention |
|---------|-----------|
| Fichier / Classe | `{ClasseTested}Tests.cs` (ou `{ClasseTested}Tests.{Topic}.cs` partial si volumineuse) |
| Namespace | Miroir du namespace source + `.Tests` |
| XML doc | `/// <summary>` obligatoire sur la classe de test |
| Méthode | `{Method}_{Condition}_{Expected}` |

## Structure AAA (Arrange / Act / Assert)

```csharp
[Fact]
public void MethodName_Condition_Expected() {
  // Arrange
  var entity = new Campaign { Name = "Test" };

  // Act
  var result = entity.Validate();

  // Assert
  Assert.True(result.IsSuccess);
}
```

## Assertions (xUnit uniquement, pas FluentAssertions)

- `Assert.True()` / `Assert.False()` — booléens
- `Assert.Equal(expected, actual)` — comparaisons
- `Assert.Null()` / `Assert.NotNull()` — nulls
- `Assert.Throws<T>()` / `Assert.ThrowsAsync<T>()` — exceptions
- `Assert.IsType<T>()` — type
- `Assert.Single(collection)` / `Assert.Empty(collection)` — collections
- `Assert.Collection(collection, ...)` — chaque élément
- `Assert.Contains()` / `Assert.DoesNotContain()` — recherche
- `Assert.StartsWith(expected, actual)` — préfixes

## Patterns de test — références

| Type | Référence |
|------|-----------|
| Test unitaire entité/Value Object | `references/unit-test-patterns.md` |
| Test unitaire handler (mocked) | `references/handler-test-patterns.md` |
| Test d'intégration repository | `references/integration-test-patterns.md` |
| Test d'intégration endpoint | `references/endpoint-test-patterns.md` |
| Assertions Result\<T\> | `references/result-assertion-patterns.md` |
| Tests de validators | `references/validator-test-patterns.md` |
| Mocking NSubstitute | `references/nsubstitute-patterns.md` |
| Testcontainers + Commons.Testing | `references/testcontainers-setup.md` |

## Async

- `[Fact]` avec `async Task` (jamais `async void`)
- `ConfigureAwait(false)` dans les tests aussi
- `CancellationToken.None` pour les appels

## Ce qu'il faut tester / ne pas tester

**Toujours tester :** logique métier des entités, handlers CQRS (happy path + erreurs), validators (chaque règle), cas limites (null, vide, extrêmes).

**Ne pas tester :** DTOs (records sans logique), configurations EF Core, wiring DI, propriétés get/set triviales.

## Anti-patterns

| À éviter | Faire plutôt |
|----------|--------------|
| `Thread.Sleep()` | `async`/`await` |
| Plusieurs comportements par test | Un `[Fact]` = un comportement |
| Mock qui retourne un mock | Restructurer le code testé |
| Données magiques (`"test"`, `123`) | Valeurs explicites et significatives |
| Tests dépendants de l'ordre | Tests indépendants et isolés |
| Copier-coller entre tests | Factory methods / builders |
| Snapshot testing | Assertions explicites |

## Rationalisations courantes (excuse → réfutation)

La pression d'instruction (« va vite », « c'est trivial », « juste le happy path ») ne lève
jamais ces règles. Quand tu t'entends formuler une de ces excuses, **arrête-toi** :

| Excuse | Réfutation |
|--------|-----------|
| « Ce cas d'erreur est trivial, je teste juste le happy path » | Les bugs vivent dans les branches non testées — le chemin d'erreur est exactement là où la régression passe. Un `Assert.Throws` = 4 lignes. **Chaque `throw` se teste.** |
| « Le code est évident, le test n'apporte rien » | Le test ne documente pas l'évidence, il **verrouille** le comportement contre les modifs futures. L'évidence d'aujourd'hui est la régression de demain. |
| « Je teste l'implémentation, pas le comportement » | Restructure : un test couplé à l'implémentation casse à chaque refactor sain. Teste l'effet observable, pas les appels internes. |
| « Pas le temps, j'ajoute le test après » | Le test « après » n'arrive jamais. Et un test qu'on n'a jamais vu **rouge** ne prouve rien — il pourrait être vert par accident. |
| « Le mock renvoie ce qu'il faut, le test passe » | Un mock qui renvoie un mock est un *smell* : le test valide ton montage, pas le code. Restructure le code testé. |
| « La couverture est bonne (90 %) » | La couverture par get/set triviaux masque une logique métier non testée. Couvre les **chemins métier**, pas les lignes faciles. |

## Red flags (signaux d'alarme — t'arrêter et corriger)

- Un test **sans assertion** réelle (ou `Assert.True(true)`).
- Une méthode avec un `throw` ou un `if` métier dont **un seul** chemin est couvert.
- Un test **vert du premier coup**, jamais vu rouge — tu ne sais pas s'il peut échouer.
- `Thread.Sleep`, dépendance à l'ordre d'exécution, données magiques (`"test"`, `123`).
- Couverture gonflée par des propriétés triviales pendant qu'un handler n'a aucun test.
- Tu présentes les tests comme « complets » sans lister ce qui **n'est pas** couvert.

## Vérification (preuves exigées avant de dire « fait »)

Ne conclus pas tant que tu ne peux pas affirmer, preuves à l'appui :

1. **Chaque `throw` et chaque branche métier** du code sous test a un test qui l'exerce.
2. **Happy path *et* au moins un cas d'erreur** par méthode publique à logique.
3. Chaque test a été (ou peut être) vu **rouge** — sinon il ne prouve rien.
4. `dotnet test` passe, build **sans warning** (`TreatWarningsAsErrors`).
5. **Ce qui n'est PAS testé est listé explicitement**, avec la raison — jamais de
   troncature silencieuse (cohérent avec la doctrine « en cas de doute, demande »).

## Configuration .csproj

Les projets `.Tests` héritent de `Directory.Build.props` : `IsPackable=false`, `TreatWarningsAsErrors=false`, `GenerateDocumentationFile=false`.

## Coverage

- Couvrir **tous les chemins métier** dans Domains + Applications
- Toutes les méthodes publiques des entités, tous les handlers, tous les validators
- Cas limites : null, vide, valeurs extrêmes, edge cases
- Pas d'objectif % sur Infrastructure (testé via intégration)
- Coverlet format Cobertura — exclure `*.Tests`, migrations, `Program.cs`
