---
name: api-design
description: Concevoir et documenter des APIs REST conformes aux conventions Acme (Minimal API .NET, RFC 7807, CQRS). Utilise ce skill dès qu'un utilisateur veut concevoir un endpoint, définir un contrat d'API, choisir les codes HTTP, structurer les réponses, ou documenter une API. Se déclenche aussi pour "ajouter un endpoint", "contrat API", "REST", "OpenAPI", "réponse d'erreur", "pagination", "Problem Details".
---

# API Design

Skill de conception d'APIs REST aligné sur les conventions du codebase Acme. S'appuie sur les Minimal API .NET et le pipeline CQRS.

## Principes

1. **Resource-centric** — les URLs représentent des ressources, pas des actions
2. **CQRS via HTTP** — GET pour les lectures, POST/PUT/PATCH/DELETE pour les écritures
3. **RFC 7807 Problem Details** — format standard pour toutes les erreurs
4. **Convention over configuration** — les patterns sont cohérents entre tous les endpoints

## Conventions de routage

### Structure des URLs

```
/api/{resource-kebab-case}/{id?}/{action-kebab-case?}
```

| Pattern | Méthode | Usage | Exemple |
|---------|---------|-------|---------|
| `/api/{resource}/{id}` | GET | Récupérer une ressource par id | `/api/kyc-review/{kycReviewId}` |
| `/api/{resource}/list` | POST | Lister avec pagination/filtrage | `/api/kyc-review/list` |
| `/api/{resource}/{id}/{action}` | POST | Action métier sur une ressource | `/api/kyc-review/{id}/validate` |
| `/api/{resource}/{id}/{sub-resource}` | PATCH | Mise à jour partielle | `/api/kyc-review/{id}/note` |
| `/api/{resource}` | POST | Créer une ressource | `/api/kyc-review` |

### Règles de nommage

- **Kebab-case singulier** pour les ressources : `/api/kyc-review` (pas `kyc-reviews`)
- **Kebab-case** pour les actions : `/compliance-opinion` (pas `complianceOpinion`)
- **Pas de versioning dans l'URL** — version dans les métadonnées OpenAPI uniquement
- **Préfixe `/api/`** pour toutes les routes métier

Pour le détail → lire `references/routing-conventions.md`

## Réponses

### Succès

| Status | Usage | Body |
|--------|-------|------|
| `200 OK` | GET réussi, POST list | Payload direct (pas d'enveloppe sauf list) |
| `201 Created` | Création réussie | ID de la ressource + header `Location` |
| `204 No Content` | Action/PATCH réussi | Pas de body |

### Pagination (POST `/list`)

Enveloppe `ListResponse<T>` standard :

```json
{
  "skipRows": 0,
  "maxRows": 20,
  "totalRows": 150,
  "hasNextPage": true,
  "items": [...]
}
```

La requête de liste est envoyée en POST body (pas en query params) :

```json
{
  "skipRows": 0,
  "maxRows": 20,
  "filters": [
    { "column": "Status", "value": "PendingValidation" }
  ],
  "orderBy": [
    { "column": "CreatedOn", "descending": true }
  ]
}
```

Pour le détail → lire `references/response-patterns.md`

### Erreurs (RFC 7807 Problem Details)

Les erreurs domaine retournent un Problem Details conforme RFC 7807 via `Result.Error.ToProblemDetails()` :

```json
{
  "type": "https://datatracker.ietf.org/doc/html/rfc7807#section-3.1",
  "title": "Validation Failed",
  "status": 400,
  "detail": "Le nom est requis.",
  "code": "VALIDATION_ERROR",
  "validationErrors": [
    {
      "propertyName": "Name",
      "errorCode": "REQUIRED",
      "errorMessage": "Le nom est requis.",
      "expectedValue": null
    }
  ]
}
```

Pour le mapping complet → lire `references/error-handling.md`

## Mapping ErrorType → HTTP

| ErrorType | Status | Title |
|-----------|--------|-------|
| `Validation` | 400 | Validation Failed |
| `Authentication` | 401 | Authentication Required |
| `Authorization` | 403 | Access Forbidden |
| `NotFound` | 404 | Resource Not Found |
| `Timeout` | 408 | Request Timeout |
| `Conflict` | 409 | Resource Conflict |
| `BusinessRule` | 422 | Business Rule Violation |
| `RateLimit` | 429 | Rate Limit Exceeded |
| `Database` | 500 | Database Error |
| `Generic` | 500 | An Error Occurred |
| `Network` | 502 | Network Error |
| `ServiceUnavailable` | 503 | Service Unavailable |
| `External` | 500 | Internal Server Error (default) |

## OpenAPI

- Chaque endpoint déclare `.WithName()`, `.WithSummary()`, `.Produces<T>()`, `.ProducesProblem()`
- Scalar UI pour la documentation interactive (pas Swagger UI)
- JWT Bearer comme schéma de sécurité
- Header `X-Site-Code` pour le multi-tenancy

## Sécurité

- Authentification JWT Bearer (Keycloak)
- `.RequireAuthorization()` sur les route groups
- Policies par endpoint pour les rôles spécifiques
- `.DisableAntiforgery()` sur les endpoints API
- CORS configuré pour le frontend

## Références

- `references/routing-conventions.md` — nommage URLs, groupes, registration
- `references/response-patterns.md` — réponses succès, pagination, enveloppes
- `references/error-handling.md` — RFC 7807, ErrorType mapping, validation errors
- `references/security-patterns.md` — auth, CORS, rate limiting
