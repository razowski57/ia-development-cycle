# Sécurité API

## Authentification — JWT Bearer (Keycloak)

```csharp
// WebApplicationBuilderExtensions.cs
// Acme utilise AddKeycloakJwtBearer (extension Aspire Keycloak)
builder.Services
  .AddAuthentication()
  .AddKeycloakJwtBearer(
    serviceName: "keycloak", // Nom du service Aspire
    realm: "Acme",
    options => {
      options.Audience = "{app}-api"; // ex: "kyccampaigns-api"
      options.RequireHttpsMetadata = !builder.Environment.IsDevelopment();
    });
```

### Configuration

| Paramètre | Valeur |
|-----------|--------|
| Schéma | JWT Bearer |
| Provider | Keycloak |
| Audience | `{app}-api` (ex: `kyccampaigns-api`) |
| HTTPS metadata | Requis sauf en dev |
| Token location | Header `Authorization: Bearer {token}` |

## Autorisation

### Route group level

```csharp
var group = app
  .MapGroup("/api/kyc-review")
  .RequireAuthorization(); // Tous les endpoints du groupe nécessitent auth
```

### Per-endpoint policies

```csharp
GetKycReview.Map(group);  // Hérite de RequireAuthorization du groupe

// Endpoint avec policy spécifique
group.MapPost("/{id}/validate", HandleAsync)
  .RequireAuthorization(Policies.ComplianceTeam);
```

## Multi-tenancy — résolution du tenant

> ⚠️ **La résolution du tenant est une décision d'architecture du produit** (ADR), pas une convention
> de stack. Ce skill n'impose aucun mécanisme — il impose les quatre garde-fous ci-dessous.

- **Une donnée contrôlée par le client ne confère jamais l'accès à un tenant.** Un en-tête HTTP, une
  query string ou un champ de corps peuvent servir à *sélectionner* parmi les tenants auxquels le
  sujet **authentifié** a droit ; ils ne peuvent jamais *établir* ce droit. Toute valeur de ce type est
  validée contre les droits du sujet avant d'être retenue.
- **Le tenant est posé une seule fois**, au plus tôt dans le pipeline, dans un porteur de contexte
  unique. Il n'est jamais redéduit dans un handler, un repository ou un worker.
- **Le filtrage repose sur un mécanisme qui ne peut pas être oublié** : filtre global de l'ORM et/ou
  Row-Level Security côté SGBD. Le filtrage explicite en repository est une **défense en profondeur**,
  pas la garantie.
- **Contexte de tenant absent ⟹ aucune donnée**, jamais « toutes les données ». Un défaut de câblage
  doit produire une panne visible, pas une fuite silencieuse.

Le nom de la classe de base des entités de tenant vient du langage ubiquitaire du produit
(`.ai/context.md`) — voir le skill `dotnet-architecture`.

### Exemple — sélection par en-tête, validée *(produit « Acme »)*

Une mise en œuvre parmi d'autres, **à ne pas reprendre telle quelle** :

- `UserSyncMiddleware` **lit le header `X-Site-Code`, vérifie que le sujet authentifié a accès à ce
  site, et pose le contexte de tenant** — le header sélectionne, il n'autorise pas ; l'extraction se
  fait **une seule fois**, dans le middleware qui pose le contexte (garde-fou n° 2)
- `SiteAuthorizationHandler` s'appuie ensuite sur le **contexte déjà posé** — il ne relit jamais le
  header
- `UserSyncMiddleware` synchronise aussi les claims JWT (rôles, identité) avec le contexte utilisateur interne
- `SiteCodeHeaderOperationTransformer` documente automatiquement le header dans OpenAPI
- Les entités de tenant sont filtrées par site dans les repositories

## Rate Limiting

```csharp
app.UseRateLimiter();
```

- Configuré via `appsettings.json`
- Appliqué globalement via middleware
- Retourne 429 Too Many Requests

## CORS

```csharp
builder.Services.AddCors(options => {
  options.AddPolicy("Frontend", policy => {
    policy
      .WithOrigins(frontendUrls)
      .AllowAnyMethod()
      .AllowAnyHeader()
      .AllowCredentials();
  });
});

app.UseCors("Frontend");
```

## Pipeline middleware

Ordre d'exécution (important) :

```csharp
app.UseCors("Frontend");
if (!app.Environment.IsDevelopment()) {
  app.UseHttpsRedirection();
}
app.UseAuthentication();
app.UseRateLimiter();
app.UseUserSync();          // Sync JWT claims → user context (custom middleware)
app.UseAuthorization();
app.UseExceptionHandler();
app.UseStatusCodePages();
app.MapBusinessEndPoints();
```

> `UseUserSync()` *(exemple « Acme »)* est un middleware custom (`UserSyncMiddleware`) qui pose le contexte de tenant et synchronise les claims JWT avec le contexte utilisateur interne. Il doit être placé **après** `UseAuthentication()` et **avant** `UseAuthorization()` : le tenant candidat doit être validé contre un sujet déjà authentifié, jamais avant.
>
> Le point d'insertion est générique ; le **mécanisme de résolution** (en-tête, claim, sous-domaine, jeton de service) est propre au produit.

## Anti-forgery

```csharp
// APIs : désactiver l'anti-forgery (pas de cookies, JWT seulement)
.DisableAntiforgery()
```

## Règles

- `.RequireAuthorization()` sur les route groups (pas sur chaque endpoint)
- Policies spécifiques uniquement quand un rôle particulier est requis
- JWT Bearer — pas de cookies, pas de sessions
- Rate limiting global via middleware
- CORS configuré pour les URLs frontend spécifiques
- `.DisableAntiforgery()` sur les endpoints POST/PUT/PATCH API
- **Le tenant courant est validé contre le sujet authentifié** — jamais retenu tel quel depuis une entrée client
