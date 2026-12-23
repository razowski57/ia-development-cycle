# Patterns — DI Registration

## ServiceCollectionExtensions

Chaque couche expose une méthode d'extension `ServiceCollectionExtensions` pour enregistrer ses services :

```csharp
// {Domain}.Infrastructure/ServiceCollectionExtensions.cs
public static class ServiceCollectionExtensions {
  public static IServiceCollection Add{Domain}Infrastructure(this IServiceCollection services) {
    services.AddDbContext<{Domain}DbContext>();
    services.AddScoped<I{Entity}Repository, {Entity}Repository>();
    return services;
  }
}
```

## Conventions

- `AddMediator` pour les handlers (open-generic registration)
- **Validators** — `Singleton` si stateless, `Scoped` si injection de services
- **Repositories** — toujours `Scoped` (lié au DbContext)
- **Decorators** — open-generic pour les pipeline behaviors (logging, validation, transaction)
- Pas de Service Locator — toujours injection par constructeur
