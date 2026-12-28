# Patterns de Réponse

## Réponse directe (GET single)

```json
// GET /api/kyc-review/{id} → 200 OK
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "personNumber": "123456",
  "status": "PendingValidation",
  "assignedTeam": {
    "id": "...",
    "name": "Compliance"
  },
  "person": {
    "firstName": "Jean",
    "lastName": "Dupont"
  }
}
```

Pas d'enveloppe — le payload est retourné directement.

## Réponse paginée (POST `/list`)

### Requête

```json
// POST /api/kyc-review/list
{
  "skipRows": 0,
  "maxRows": 20,
  "filters": [
    { "column": "Status", "value": "PendingValidation" },
    { "column": "AssignedTeam", "value": "Compliance" }
  ],
  "orderBy": [
    { "column": "CreatedOn", "descending": true }
  ]
}
```

### Réponse

```json
// 200 OK
{
  "skipRows": 0,
  "maxRows": 20,
  "totalRows": 150,
  "hasNextPage": true,
  "items": [
    {
      "id": "...",
      "personNumber": "123456",
      "status": "PendingValidation"
    }
  ]
}
```

### Type C# correspondant

```csharp
public record ListResponse<TModel> where TModel : IModel {
  public required int SkipRows { get; init; }
  public required int MaxRows { get; init; }
  public required int TotalRows { get; init; }
  public required bool HasNextPage { get; init; }
  public required IEnumerable<TModel> Items { get; init; }
}
```

### Limites de pagination

- Default : 20 items
- Maximum : 1000 items (défini par `ListRequest.MaxAllowedRows`)
- La limite est appliquée via `ListRequest.Sanitize()` (pas dans le handler)

## Réponse de création (POST)

```
POST /api/kyc-review → 201 Created
Header: Location: /api/kyc-review/{newId}
Body: Le StronglyTypedId sérialisé (format "TypeName-Guid")
```

> **Note** : le body de la réponse 201 contient le StronglyTypedId directement (ex: `"KycReviewId-550e8400-e29b-41d4-a716-446655440000"`), pas un objet `{ "id": "..." }`. Le format de sérialisation est défini par `StronglyTypedIdJsonConverter` dans `Commons.Json`.

## Réponse d'action (POST action / PATCH)

```
// POST /api/kyc-review/{id}/validate → 204 No Content
// PATCH /api/kyc-review/{id}/note → 204 No Content
(pas de body)
```

## File upload / download

Les fichiers sont gérés en `byte[]` dans les DTOs. Le framework .NET sérialise/désérialise automatiquement en base64 dans le JSON.

### Upload

- Le DTO de commande contient une propriété `byte[] Content`
- Le framework convertit automatiquement le base64 JSON → `byte[]`
- Voir les DTOs du projet pour les exemples concrets (pas de convention générique)

### Download

```csharp
// Endpoint de téléchargement — retourne le fichier via Results.File
return Results.File(
  [.. doc.Content],
  doc.ContentType ?? "application/octet-stream",
  doc.FileName);
```

- `Results.File()` pour les réponses binaires
- `.Produces<byte[]>(StatusCodes.Status200OK, "application/octet-stream")` dans l'OpenAPI

## Règles

- GET retourne le payload direct (pas d'enveloppe)
- POST `/list` retourne `ListResponse<T>` avec pagination metadata
- POST création retourne 201 + Location header + ID
- POST action / PATCH retourne 204 No Content
- Les filtres et le tri passent dans le body POST (pas en query params)
- Les fichiers sont base64 dans le JSON
