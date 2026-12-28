# Patterns — Entité + StronglyTypedId

## StronglyTypedId

```csharp
using Commons.Domains.StrongIdentifier;

namespace {Domain}.Domains.Entities.Ids;

/// <summary>
/// Identifiant unique pour <see cref="{Entity}"/>.
/// </summary>
public sealed record {Entity}Id(Guid Value)
  : StronglyTypedId<{Entity}Id, Guid>(Value) {

  /// <summary>Crée un nouvel identifiant.</summary>
  /// <returns>Une nouvelle instance avec un GUID aléatoire.</returns>
  public static {Entity}Id New() => new(Guid.NewGuid());

  /// <summary>Identifiant vide (valeur par défaut).</summary>
  public static readonly {Entity}Id Empty = new(Guid.Empty);
}
```

## Entité simple (multi-tenant)

> `{TenantEntity}` — classe de base porteuse de la clé de tenant. Son nom vient du **langage
> ubiquitaire du produit** (`.ai/context.md`) : `SiteEntity`, `TenantEntity`,
> `OrganizationScopedEntity`… Ne jamais coder en dur le nom d'un autre produit.

```csharp
namespace {Domain}.Domains.Entities;

/// <summary>
/// {Description de l'entité}.
/// </summary>
public sealed class {Entity}: {TenantEntity}<{Entity}Id> {
  /// <summary>{Description}.</summary>
  public required string Name { get; init; }

  /// <summary>{Description}.</summary>
  public string? Description { get; set; }

  /// <summary>{Description de la relation}.</summary>
  public {RelatedEntity}Id {RelatedEntity}Id { get; init; }

  /// <summary>Navigation vers <see cref="{RelatedEntity}"/>.</summary>
  public {RelatedEntity}? {RelatedEntity} { get; init; }
}
```

## Entité avec logique métier

```csharp
/// <summary>
/// {Description de l'entité avec logique}.
/// </summary>
public sealed class {Entity}: {TenantEntity}<{Entity}Id> {
  /// <summary>Nom de l'entité.</summary>
  public required string Name { get; init; }

  /// <summary>Statut courant.</summary>
  public {Status}Type Status { get; private set; } = {Status}Type.Draft;

  /// <summary>
  /// Valide l'entité. Vérifie les préconditions métier.
  /// </summary>
  /// <returns>Result indiquant le succès ou l'erreur.</returns>
  public Result<Unit> Validate() {
    if (Status != {Status}Type.Draft) {
      return Result.Failure<Unit>(
        ResultError.Validation("Seul un brouillon peut être validé."));
    }

    Status = {Status}Type.Validated;
    return Result.Success(Unit.Value);
  }
}
```

## Value Object

```csharp
namespace {Domain}.Domains.Entities;

/// <summary>
/// {Description du value object}.
/// </summary>
public sealed record {ValueObject}(
  string Field1,
  string Field2) {

  /// <summary>Crée une instance validée.</summary>
  /// <returns>Result contenant le value object ou une erreur de validation.</returns>
  public static Result<{ValueObject}> Create(string field1, string field2) {
    if (string.IsNullOrWhiteSpace(field1)) {
      return Result.Failure<{ValueObject}>(
        ResultError.Validation("Field1 est requis."));
    }

    return Result.Success(new {ValueObject}(field1, field2));
  }
}
```

## Règles

- 1 fichier par entité et par StronglyTypedId
- Le StronglyTypedId est dans le sous-dossier `Ids/`
- L'entité ne contient AUCUNE annotation EF Core
- Les propriétés de navigation sont nullable (`?`) et `init`
- `required` sur les propriétés obligatoires sans valeur par défaut
- La logique métier retourne `Result<T>`, pas de throw
- **`sealed`** sur toutes les entités et records
- **Egyptian braces** : `{` sur la même ligne
- **Pas d'espace avant `:`** : `class Entity: Base {`
- Le namespace doit toujours correspondre au chemin du dossier (`#pragma warning disable IDE0130` interdit)
