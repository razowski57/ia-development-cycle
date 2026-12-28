# Conventions de Routage

## Structure des route groups

```csharp
// KycReviewEndpointExtensions.cs
public static RouteGroupBuilder MapKycReviewEndpoints(
  this IEndpointRouteBuilder endpoints) {

  var group = endpoints
    .MapGroup("/api/kyc-review")
    .WithTags("KYC Reviews")
    .RequireAuthorization();

  GetKycReview.Map(group);
  ListKycReviews.Map(group);
  RejectKycReview.Map(group);
  ValidateKycReview.Map(group);
  UpdateKycReviewNote.Map(group);

  return group;
}
```

## Registration centralisée

```csharp
// WebApplicationExtensions.cs
public static WebApplication MapBusinessEndPoints(this WebApplication app) {
  ArgumentNullException.ThrowIfNull(app);

  app.MapKycReviewEndpoints();
  app.MapKycComparisonEndpoints();
  app.MapPersonComparisonCategoryEndpoints();

  return app;
}
```

## Nommage des URLs

### Règles

- **Kebab-case singulier** : `/api/kyc-review` (pas `/api/kycReview` ni `/api/kyc-reviews`)
- **Actions en sous-routes POST** : `/api/kyc-review/{id}/reject`
- **Pas de verbes dans les noms de ressources** : `/api/kyc-review`, pas `/api/get-kyc-review`
- **Sous-ressources en kebab-case** : `/api/kyc-review/{id}/compliance-opinion`

### Mapping méthode HTTP → action

| Action | Méthode | Route | Exemple |
|--------|---------|-------|---------|
| Récupérer par ID | GET | `/{id}` | `GET /api/kyc-review/{kycReviewId}` |
| Lister (paginé) | POST | `/list` | `POST /api/kyc-review/list` |
| Créer | POST | `/` | `POST /api/kyc-review` |
| Modifier complètement | PUT | `/{id}` | `PUT /api/kyc-review/{kycReviewId}` |
| Modifier partiellement | PATCH | `/{id}/{champ}` | `PATCH /api/kyc-review/{id}/note` |
| Supprimer | DELETE | `/{id}` | `DELETE /api/kyc-review/{kycReviewId}` |
| Action métier | POST | `/{id}/{action}` | `POST /api/kyc-review/{id}/validate` |

### Pourquoi POST pour les listes ?

Les listes avec filtrage et tri complexes nécessitent un body structuré (filtres, orderBy, pagination). GET avec query params est limité en taille et en expressivité. POST `/list` permet :
- Filtres complexes avec opérateurs
- Tri multi-colonnes
- Pas de limite de longueur d'URL

## OpenAPI metadata

```csharp
internal static class GetKycReview {
  public static RouteHandlerBuilder Map(RouteGroupBuilder group) =>
    group.MapGet("/{kycReviewId}", HandleAsync)
      .WithName(nameof(GetKycReview))
      .WithSummary("Retrieve a KYC review by identifier.")
      .WithDescription("Returns the full review detail including person data.")
      .Produces<GetKycReviewResponse>(StatusCodes.Status200OK)
      .ProducesProblem(StatusCodes.Status404NotFound)
      .ProducesProblem(StatusCodes.Status500InternalServerError);
}
```

### Règles OpenAPI

- `.WithName(nameof(Class))` — identifiant unique
- `.WithSummary()` — description courte (1 ligne)
- `.WithDescription()` — description longue (optionnel)
- `.Produces<T>(status)` — succès avec body (200, 201)
- `.Produces(status)` — succès/erreur sans body (204, 401, 403)
- `.ProducesProblem(status)` — erreur avec ProblemDetails (404, 409, 422, 500, 502). **Convention cible** — certains endpoints Acme legacy utilisent encore `.Produces(status)` sans le type ProblemDetails
- `.ProducesProblem(StatusCodes.Status400BadRequest)` — erreur de validation avec ProblemDetails (Acme utilise un format `validationErrors` custom, pas le `errors` standard de `HttpValidationProblemDetails` — donc `.ProducesValidationProblem()` déclarerait un schéma OpenAPI incorrect)

## Anti-patterns

- **Verbes dans les URLs** : `/api/getKycReview` → utiliser GET `/api/kyc-review/{id}`
- **Pluriel** : `/api/kyc-reviews` → utiliser le singulier `/api/kyc-review`
- **GET avec filtres complexes** : `/api/kyc-review?status=X&sort=Y` → utiliser POST `/list`
- **Version dans l'URL** : `/api/v2/kyc-review` → pas de versioning URL
