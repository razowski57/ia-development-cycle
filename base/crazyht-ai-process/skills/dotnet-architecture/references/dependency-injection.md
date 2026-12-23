# Dependency Injection

## Principes

- Composition root dans le Host/AppHost (ou le projet Api pour les slices)
- Chaque couche expose une méthode d'extension `Add{Layer}Services()`
- Les dépendances remontent : Infrastructure enregistre ses services + ceux d'Applications
- Les lifetimes sont explicites et justifiés

## Organisation des registrations

### Par couche

Chaque projet expose une méthode d'extension sur `IServiceCollection` :

```
{Domain}.Api/
  └── ServiceCollectionExtensions.cs       → Add{Domain}ApiServices()

{Domain}.Applications/
  └── ServiceCollectionExtensions.cs       → Add{Domain}ApplicationServices()

{Domain}.Infrastructure/
  └── ServiceCollectionExtensions.cs       → Add{Domain}InfrastructureServices()
```

### Chaîne d'appel

```
Host/Program.cs
  └── Add{Domain}ApiServices()
        └── Add{Domain}InfrastructureServices()
              └── Add{Domain}ApplicationServices()
```

L'Api enregistre tout — l'appelant n'a qu'un seul point d'entrée.

## Lifetime Management

| Type | Lifetime | Justification |
|------|----------|---------------|
| DbContext | Scoped | 1 instance par requête HTTP |
| Repositories | Scoped | Dépendent du DbContext (scoped) |
| Handlers | Transient | Stateless, créés à chaque requête |
| Validators | Transient | Stateless |
| Mediator | Scoped | Pipeline lié à la requête |
| IUserAccessor | Scoped | Dépend du HttpContext |
| Configuration/Options | Singleton | Chargés une fois au démarrage |
| Services d'infrastructure | Scoped ou Singleton | Selon l'état interne |

### Règles

- **Scoped** : tout ce qui dépend de la requête HTTP ou du DbContext
- **Transient** : stateless, pas de dépendance scoped
- **Singleton** : configuration, cache, services thread-safe sans état mutable
- JAMAIS : un Singleton qui dépend d'un Scoped (violation de lifetime)

## Options Pattern

La configuration est typée via le pattern Options :

```
appsettings.json → IOptions<T> / IOptionsSnapshot<T>
```

### Conventions

- 1 classe de config par section : `sealed class {Feature}Settings`
- Enregistrement : `services.Configure<T>(configuration.GetSection("Key"))`
- Injection : `IOptions<T>` (singleton) ou `IOptionsSnapshot<T>` (scoped, rechargeable)
- Validation des options au démarrage : `.ValidateDataAnnotations().ValidateOnStart()`

## Secrets Management

- En local : `dotnet user-secrets` ou variables d'environnement Aspire
- En CI/CD : variables GitLab CI protégées
- En production : variables d'environnement injectées par K8s (ConfigMaps/Secrets)
- JAMAIS dans `appsettings.json` commité en source control

## Anti-patterns à éviter

- **Service Locator** — ne pas résoudre des services via `IServiceProvider` dans le code métier
- **Registration oubliée** — un service non enregistré cause une erreur runtime, pas compilation
- **Lifetime mismatch** — un Singleton qui capture un Scoped = bug silencieux
- **Constructor over-injection** — plus de 4-5 dépendances = le service fait trop de choses
- **Static dependencies** — préférer l'injection à l'accès statique
