# Gestion des Erreurs — RFC 7807 Problem Details

## Format standard

Les erreurs domaine (via `Result.Error.ToProblemDetails()`) retournent un Problem Details conforme RFC 7807. C'est la convention cible — certains endpoints Acme legacy utilisent encore `Results.NotFound(string)` mais les nouveaux endpoints doivent utiliser `ToProblemDetails()` systématiquement.

```json
{
  "type": "https://datatracker.ietf.org/doc/html/rfc7807#section-3.1",
  "title": "Validation Failed",
  "status": 400,
  "detail": "Le nom est requis et ne peut pas être vide.",
  "code": "VALIDATION_ERROR"
}
```

## Erreur de validation (400)

```json
{
  "type": "https://datatracker.ietf.org/doc/html/rfc7807#section-3.1",
  "title": "Validation Failed",
  "status": 400,
  "detail": "One or more validation errors occurred.",
  "code": "VALIDATION_ERROR",
  "validationErrors": [
    {
      "propertyName": "Name",
      "errorCode": "REQUIRED",
      "errorMessage": "Le nom est requis.",
      "expectedValue": null
    },
    {
      "propertyName": "Email",
      "errorCode": "INVALID_FORMAT",
      "errorMessage": "L'email n'est pas valide.",
      "expectedValue": "user@domain.com"
    }
  ]
}
```

## Erreur métier (422)

```json
{
  "type": "https://datatracker.ietf.org/doc/html/rfc4918#section-11.2",
  "title": "Business Rule Violation",
  "status": 422,
  "detail": "Review must be in 'PendingValidation' status to validate.",
  "code": "INVALID_STATE_TRANSITION"
}
```

## Mapping complet ErrorType → HTTP

| ErrorType | Status | Title | RFC |
|-----------|--------|-------|-----|
| `Validation` | 400 | Validation Failed | RFC 7807 §3.1 |
| `Authentication` | 401 | Authentication Required | RFC 7235 §3.1 |
| `Authorization` | 403 | Access Forbidden | RFC 7231 §6.5.3 |
| `NotFound` | 404 | Resource Not Found | RFC 7231 §6.5.4 |
| `Timeout` | 408 | Request Timeout | RFC 7231 §6.5.7 |
| `Conflict` | 409 | Resource Conflict | RFC 7231 §6.5.8 |
| `BusinessRule` | 422 | Business Rule Violation | RFC 4918 §11.2 |
| `RateLimit` | 429 | Rate Limit Exceeded | RFC 6585 §4 |
| `Database` | 500 | Database Error | RFC 7231 §6.6.1 |
| `Generic` | 500 | An Error Occurred | RFC 7231 §6.6.1 |
| `Network` | 502 | Network Error | RFC 7231 §6.6.3 |
| `ServiceUnavailable` | 503 | Service Unavailable | RFC 7231 §6.6.4 |
| `External` | 500 | Internal Server Error (default) | RFC 7231 §6.6.1 |

## Implémentation C# — Result → Problem Details

```csharp
// Dans ResultHttpExtensions.cs
public static IResult ToProblemDetails(this ResultError error) {
  var (status, uri, title) = Map(error.Type);
  var problem = new ProblemDetails {
    Type = uri.ToString(),
    Title = title,
    Status = status,
    Detail = error.Message,
  };
  problem.Extensions["code"] = error.Code;

  if (error.HasValidationErrors && error.ValidationErrors is not null) {
    problem.Extensions["validationErrors"] = error.ValidationErrors
      .Select(e => new {
        e.PropertyName,
        e.ErrorCode,
        e.ErrorMessage,
        e.ExpectedValue
      })
      .ToArray();
  }

  return Results.Problem(
    detail: problem.Detail,
    statusCode: problem.Status,
    title: problem.Title,
    type: problem.Type,
    extensions: problem.Extensions);
}

// Map interne : ErrorType → (status, uri, title)
// Séparé en deux méthodes : erreurs client + erreurs serveur/transientes
private static (int, Uri, string) Map(ErrorType type) =>
  type switch {
    ErrorType.Validation => (StatusCodes.Status400BadRequest, BadRequestUri, "Validation Failed"),
    ErrorType.Authentication => (StatusCodes.Status401Unauthorized, UnauthorizedUri, "Authentication Required"),
    ErrorType.Authorization => (StatusCodes.Status403Forbidden, ForbiddenUri, "Access Forbidden"),
    ErrorType.NotFound => (StatusCodes.Status404NotFound, NotFoundUri, "Resource Not Found"),
    ErrorType.Conflict => (StatusCodes.Status409Conflict, ConflictUri, "Resource Conflict"),
    ErrorType.BusinessRule => (StatusCodes.Status422UnprocessableEntity, UnprocessableEntityUri, "Business Rule Violation"),
    _ => MapServerOrTransient(type)
  };

private static (int, Uri, string) MapServerOrTransient(ErrorType type) =>
  type switch {
    ErrorType.RateLimit => (StatusCodes.Status429TooManyRequests, TooManyRequestsUri, "Rate Limit Exceeded"),
    ErrorType.ServiceUnavailable => (StatusCodes.Status503ServiceUnavailable, ServiceUnavailableUri, "Service Unavailable"),
    ErrorType.Timeout => (StatusCodes.Status408RequestTimeout, RequestTimeoutUri, "Request Timeout"),
    ErrorType.Database => (StatusCodes.Status500InternalServerError, InternalServerErrorUri, "Database Error"),
    ErrorType.Network => (StatusCodes.Status502BadGateway, BadGatewayUri, "Network Error"),
    ErrorType.Generic => (StatusCodes.Status500InternalServerError, InternalServerErrorUri, "An Error Occurred"),
    _ => (StatusCodes.Status500InternalServerError, InternalServerErrorUri, "Internal Server Error")
  };
```

## Extensions du Problem Details

| Champ | Type | Présence | Description |
|-------|------|----------|-------------|
| `code` | string | Toujours | Code d'erreur domaine (ex: `VALIDATION_ERROR`) |
| `validationErrors` | array | Si validation | Liste des erreurs par champ |
| `exceptionType` | string | Si exception présente | Nom du type d'exception (via `ResultError.Exception`) |
| `stackTrace` | string | Dev only | Stack trace (ajouté par `AddProblemDetails` en dev uniquement) |

> **Attention** : dans le code Acme actuel, `exceptionType` est ajouté par `ResultHttpExtensions` dès qu'un `ResultError` contient une `Exception` — y compris en production. Le `stackTrace` est ajouté séparément par `AddProblemDetails` en dev uniquement. Évaluer si `exceptionType` devrait être conditionné à l'environnement.

## Règles

- Le `stackTrace` ne doit apparaître qu'en développement (géré par `AddProblemDetails`)
- Le `exceptionType` fuite actuellement en production — à évaluer comme amélioration
- JAMAIS de message technique brut dans `detail` — toujours un message lisible
- Le `code` permet au frontend de mapper vers des traductions i18n
- Les `validationErrors` permettent d'afficher les erreurs sous chaque champ du formulaire
- Le `type` est toujours une URI RFC valide
