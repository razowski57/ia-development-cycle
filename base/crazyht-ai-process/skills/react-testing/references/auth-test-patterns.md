# Patterns — Tests auth / Keycloak

## Mock du module auth

Mocker le module auth pour les tests de composants protégés :

```typescript
vi.mock('@acme/core-ui/lib/auth', () => ({
  getAuthorizationHeaderValue: () => 'Bearer mock-token',
  getAuthAccessToken: () => 'mock-token',
}));
```

## Règles

- Mocker `@acme/core-ui/lib/auth` au top-level du fichier de test
- Fournir `getAuthorizationHeaderValue` et `getAuthAccessToken` avec des valeurs statiques
- Pour les tests d'intégration MSW, le serveur mock accepte toutes les requêtes — pas besoin de token réel
- Ne pas tester la logique Keycloak elle-même (hors scope des tests unitaires React)
