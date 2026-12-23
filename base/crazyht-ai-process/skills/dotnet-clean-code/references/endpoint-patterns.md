# Patterns — Minimal Endpoint

## Endpoint GET (par id)

```csharp
namespace {Domain}.Api.Endpoints.{Feature};

/// <summary>
/// Récupère un(e) {Entity} par son identifiant.
/// </summary>
internal static class Get{Entity} {
  public static RouteHandlerBuilder Map(RouteGroupBuilder group) =>
    group.MapGet("/{entityId}", HandleAsync)
      .WithName(nameof(Get{Entity}))
      .WithSummary("Récupère un(e) {Entity}")
      .Produces<{Entity}Response>(StatusCodes.Status200OK)
      .ProducesProblem(StatusCodes.Status404NotFound)
      .ProducesProblem(StatusCodes.Status500InternalServerError);

  private static async Task<IResult> HandleAsync(
    [FromRoute] {Entity}Id entityId,
    [FromServices] IMediator mediator,
    CancellationToken cancellationToken) {

    var result = await mediator
      .ProcessAsync(new Get{Entity}Query(entityId), cancellationToken)
      .ConfigureAwait(false);

    return result.Match(
      onSuccess: Results.Ok,
      onFailure: error => error.ToProblemDetails());
  }
}
```

## Endpoint POST (création)

```csharp
internal static class Create{Entity} {
  public static RouteHandlerBuilder Map(RouteGroupBuilder group) =>
    group.MapPost("/", HandleAsync)
      .WithName(nameof(Create{Entity}))
      .WithSummary("Crée un(e) {Entity}")
      .Produces<{Entity}Id>(StatusCodes.Status201Created)
      .ProducesProblem(StatusCodes.Status400BadRequest)
      .ProducesProblem(StatusCodes.Status500InternalServerError)
      .DisableAntiforgery();

  private static async Task<IResult> HandleAsync(
    [FromBody] Create{Entity}Request request,
    [FromServices] IMediator mediator,
    [FromServices] IUserAccessor userAccessor,
    CancellationToken cancellationToken) {

    var command = new Create{Entity}Command(
      Name: request.Name,
      Description: request.Description,
      OperatorId: userAccessor.UserId);

    var result = await mediator
      .ProcessAsync(command, cancellationToken)
      .ConfigureAwait(false);

    return result.ToCreatedResponse();
  }
}
```

## Endpoint PUT (modification)

```csharp
internal static class Update{Entity} {
  public static RouteHandlerBuilder Map(RouteGroupBuilder group) =>
    group.MapPut("/{entityId}", HandleAsync)
      .WithName(nameof(Update{Entity}))
      .WithSummary("Modifie un(e) {Entity}")
      .Produces(StatusCodes.Status204NoContent)
      .ProducesProblem(StatusCodes.Status404NotFound)
      .ProducesProblem(StatusCodes.Status400BadRequest)
      .ProducesProblem(StatusCodes.Status500InternalServerError)
      .DisableAntiforgery();

  private static async Task<IResult> HandleAsync(
    [FromRoute] {Entity}Id entityId,
    [FromBody] Update{Entity}Request request,
    [FromServices] IMediator mediator,
    [FromServices] IUserAccessor userAccessor,
    CancellationToken cancellationToken) {

    var command = new Update{Entity}Command(
      {Entity}Id: entityId,
      OperatorId: userAccessor.UserId,
      Name: request.Name);

    var result = await mediator
      .ProcessAsync(command, cancellationToken)
      .ConfigureAwait(false);

    return result.Match(
      onSuccess: _ => Results.NoContent(),
      onFailure: error => error.ToProblemDetails());
  }
}
```

## Endpoint POST (liste paginée)

```csharp
internal static class List{Entity} {
  public static RouteHandlerBuilder Map(RouteGroupBuilder group) =>
    group.MapPost("/list", HandleAsync)
      .WithName(nameof(List{Entity}))
      .WithSummary("Liste les {Entity}")
      .Produces<ListResponse<{Entity}SummaryResponse>>(StatusCodes.Status200OK)
      .ProducesProblem(StatusCodes.Status400BadRequest)
      .ProducesProblem(StatusCodes.Status500InternalServerError);

  private static async Task<IResult> HandleAsync(
    [FromBody] ListRequest request,
    [FromServices] IMediator mediator,
    CancellationToken cancellationToken) {

    var result = await mediator
      .ProcessAsync(new List{Entity}Query(request), cancellationToken)
      .ConfigureAwait(false);

    return result.Match(
      onSuccess: Results.Ok,
      onFailure: error => error.ToProblemDetails());
  }
}
```

## Route Group Registration

```csharp
namespace {Domain}.Api.Endpoints.{Feature};

/// <summary>
/// Enregistre les endpoints {Feature}.
/// </summary>
internal static class {Feature}Endpoints {
  public static RouteGroupBuilder Map{Feature}Endpoints(
    this RouteGroupBuilder group) {

    var featureGroup = group.MapGroup("/{feature-kebab}")
      .WithTags("{Feature}");

    Get{Entity}.Map(featureGroup);
    Create{Entity}.Map(featureGroup);
    Update{Entity}.Map(featureGroup);
    List{Entity}.Map(featureGroup);

    return group;
  }
}
```

## Règles

- 1 fichier = 1 endpoint (classe `internal static`)
- Méthode `Map()` statique retourne `RouteHandlerBuilder`
- Méthode `HandleAsync` privée statique
- L'endpoint ne contient AUCUNE logique métier — uniquement : parse → mediator → map response
- `[FromServices]` pour les dépendances, `[FromRoute]` pour les paramètres d'URL
- `[FromBody]` pour les payloads POST/PUT, `[AsParameters]` pour les query params complexes
- `.DisableAntiforgery()` sur les endpoints POST/PUT (APIs)
- OpenAPI metadata : `.WithName()`, `.WithSummary()`, `.Produces<T>()`, `.ProducesProblem()` (pas `.ProducesValidationProblem()` — Acme utilise un format `validationErrors` custom incompatible avec `HttpValidationProblemDetails`)
- Liste paginée : `POST /list` avec `[FromBody] ListRequest` (pas GET avec query params)
- Result mapping via `.Match()` et `error.ToProblemDetails()` (extension dans `ResultHttpExtensions`)
- Egyptian braces partout

## Contracts (Api layer)

Le dossier `{Domain}.Api/Contracts/` contient les response records :

```csharp
// internal sealed record — jamais public
internal sealed record CivilityResponse(int Id, string Label, string Code);
```

Les DTOs dans `Applications/Dtos/` sont `public sealed record` (traversent les couches).
Les Contracts dans `Api/Contracts/` sont `internal sealed record` (ne sortent pas de l'Api).

## Endpoint class structure

Chaque endpoint est dans un fichier dédié avec une classe `internal sealed` et une méthode `Map()` :

```csharp
internal sealed class Get{Entity} {
  public static void Map(IEndpointRouteBuilder app) {
    app.MapGet("/{id}", HandleAsync)
      .WithName(nameof(Get{Entity}))
      .Produces<{Entity}Response>()
      .ProducesProblem(StatusCodes.Status404NotFound);
  }
}
```

## EndpointExtensions (domain-level)

Chaque domaine expose un `EndpointExtensions` :

```csharp
public static class EndpointExtensions {
  public static IEndpointRouteBuilder Map{Domain}Endpoints(this IEndpointRouteBuilder app) {
    var group = app.MapGroup("/api/{domain}")
      .WithTags("{Domain}")
      .RequireAuthorization();
    Get{Entity}.Map(group);
    Create{Entity}.Map(group);
    return app;
  }
}
```

## WebApplicationExtensions (Host wiring)

Le Host centralise le wiring via `WebApplicationExtensions` :

```csharp
public static class WebApplicationExtensions {
  public static WebApplication MapAllEndpoints(this WebApplication app) {
    app.MapReferentialEndpoints();
    app.MapKycCampaignEndpoints();
    return app;
  }
}
```
