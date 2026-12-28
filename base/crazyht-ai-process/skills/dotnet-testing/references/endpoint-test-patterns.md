# Patterns — Tests d'endpoints (E2E via WebApplicationFactory)

## WebApplicationFactory custom

```csharp
namespace {Domain}.Api.Tests;

public class {Domain}WebApplicationFactory: WebApplicationFactory<Program>, IAsyncLifetime {
  private readonly PostgreSqlContainer _Container;

  public {Domain}WebApplicationFactory() {
    _Container = new PostgreSqlBuilder()
      .WithImage("postgres:16-alpine")
      .Build();
  }

  protected override void ConfigureWebHost(IWebHostBuilder builder) {
    builder.ConfigureServices(services => {
      // Remplacer le DbContext par celui pointant vers le container
      var descriptor = services.SingleOrDefault(
        d => d.ServiceType == typeof(DbContextOptions<{Domain}DbContext>));

      if (descriptor is not null) {
        services.Remove(descriptor);
      }

      services.AddDbContext<{Domain}DbContext>(options =>
        options.UseNpgsql(_Container.GetConnectionString()));
    });
  }

  public async Task InitializeAsync() {
    await _Container.StartAsync()
      .ConfigureAwait(false);
  }

  async Task IAsyncLifetime.DisposeAsync() {
    await base.DisposeAsync()
      .ConfigureAwait(false);

    await _Container.DisposeAsync()
      .ConfigureAwait(false);
  }
}
```

## Test d'endpoint GET

```csharp
namespace {Domain}.Api.Tests.Endpoints.{Feature};

public class Get{Entity}Tests: IClassFixture<{Domain}WebApplicationFactory> {
  private readonly HttpClient _Client;

  public Get{Entity}Tests({Domain}WebApplicationFactory factory) {
    _Client = factory.CreateClient();
  }

  [Fact]
  public async Task Get_WhenEntityExists_ShouldReturn200WithEntity() {
    // Arrange
    // ... seed l'entité via l'API ou directement en DB

    // Act
    var response = await _Client
      .GetAsync($"/api/{entities}/{entityId}")
      .ConfigureAwait(false);

    // Assert
    Assert.Equal(HttpStatusCode.OK, response.StatusCode);

    var content = await response.Content
      .ReadFromJsonAsync<{Entity}Response>()
      .ConfigureAwait(false);

    Assert.NotNull(content);
    Assert.Equal(expectedName, content.Name);
  }

  [Fact]
  public async Task Get_WhenEntityNotExists_ShouldReturn404() {
    // Arrange
    var nonExistentId = {Entity}Id.New();

    // Act
    var response = await _Client
      .GetAsync($"/api/{entities}/{nonExistentId}")
      .ConfigureAwait(false);

    // Assert
    Assert.Equal(HttpStatusCode.NotFound, response.StatusCode);
  }
}
```

## Test d'endpoint POST

```csharp
[Fact]
public async Task Post_WithValidBody_ShouldReturn201() {
  // Arrange
  var request = new Create{Entity}Request {
    Name = "Nouvelle entité via API",
    Description = "Test E2E"
  };

  // Act
  var response = await _Client
    .PostAsJsonAsync("/api/{entities}", request)
    .ConfigureAwait(false);

  // Assert
  Assert.Equal(HttpStatusCode.Created, response.StatusCode);
  Assert.NotNull(response.Headers.Location);
}

[Fact]
public async Task Post_WithInvalidBody_ShouldReturn400() {
  // Arrange
  var request = new Create{Entity}Request {
    Name = "",  // Requis mais vide
  };

  // Act
  var response = await _Client
    .PostAsJsonAsync("/api/{entities}", request)
    .ConfigureAwait(false);

  // Assert
  Assert.Equal(HttpStatusCode.BadRequest, response.StatusCode);
}
```

## Règles

- `WebApplicationFactory` pour un serveur HTTP in-process
- Testcontainers pour la DB (pas InMemory)
- `IClassFixture` pour partager la factory entre les tests d'une classe
- Tester les status codes HTTP (200, 201, 400, 404, 500)
- Tester la désérialisation de la réponse
- Les tests E2E sont les plus lents — réserver aux parcours critiques
- Egyptian braces, 2 espaces
