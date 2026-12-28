# API Layer Architecture

Le frontend consomme le backend .NET via un pipeline typé :

1. **OpenAPI spec** exposée par le backend (.NET Minimal API + `Microsoft.AspNetCore.OpenApi`)
2. **Plop codegen** (`plop.openapi.mjs`) lit la spec et génère :
   - Classes API typées par tag (ex: `KycCampaignsApiGenerated` extends `HttpClient`)
   - Zod schemas depuis `components/schemas` dans `domain/openapi/generated/schemas/`
3. **Facade pattern** : le dev crée une classe qui extends la classe générée pour ajouter de la logique custom
4. **HttpClient** dans `core-ui/src/http/` : fetch wrapper avec injection auto du token auth, tenant header, `Accept-Language`, et parsing RFC 7807 Problem Details
5. **BaseCrudService** dans `core-ui/src/api/` : abstraction CRUD générique (get, create, update, delete, search/list)
6. **useFetch** hook dans `core-ui/src/hooks/` : cache module-level, stale-while-revalidate, retry avec delay, scope par tenant + langue
7. **AppConfig** runtime : `window.__APP_CONFIG__` (injection K8s au démarrage) + `import.meta.env.VITE_*` (build-time fallback)

**Pas de proxy Vite, pas de types partagés .NET↔React** — le contrat passe par la spec OpenAPI.
