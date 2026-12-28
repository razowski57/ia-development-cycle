# Patterns — MSW 2.x setup

## API MSW 2.x

MSW 2.x utilise une API différente de la v1 :

```typescript
import { http, HttpResponse } from 'msw';
import { setupServer } from 'msw/node';

const handlers = [
  http.get('/api/kyc-campaigns', () => {
    return HttpResponse.json([
      { id: '1', name: 'Campaign 1', status: 'Draft' },
    ]);
  }),

  http.post('/api/kyc-campaigns', async ({ request }) => {
    const body = await request.json();
    return HttpResponse.json(body, { status: 201 });
  }),

  http.get('/api/kyc-campaigns/:id', ({ params }) => {
    return HttpResponse.json({ id: params.id, name: 'Test' });
  }),
];

const server = setupServer(...handlers);

beforeAll(() => server.listen());
afterEach(() => server.resetHandlers());
afterAll(() => server.close());
```

## Règles

- Importer `http` et `HttpResponse` depuis `msw` (pas `rest` qui est v1)
- Importer `setupServer` depuis `msw/node` (pas `msw/browser`)
- `server.listen()` dans `beforeAll`, `server.resetHandlers()` dans `afterEach`, `server.close()` dans `afterAll`
- Utiliser `server.use()` dans un test pour override un handler ponctuel
- `onUnhandledRequest: 'error'` pour détecter les appels API non mockés
- Utiliser `HttpResponse.json()` au lieu de `res(ctx.json())`
- Accéder aux params via destructuring : `({ params, request })`
