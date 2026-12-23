# Patterns — Tests de hooks

## Test de hook simple

```typescript
import { describe, it, expect } from 'vitest';
import { renderHook, act } from '@testing-library/react';
import { useDisclosure } from './useDisclosure';

describe('useDisclosure', () => {
  it('should start closed by default', () => {
    const { result } = renderHook(() => useDisclosure());

    expect(result.current.isOpen).toBe(false);
  });

  it('should open when open() is called', () => {
    const { result } = renderHook(() => useDisclosure());

    act(() => {
      result.current.open();
    });

    expect(result.current.isOpen).toBe(true);
  });

  it('should toggle', () => {
    const { result } = renderHook(() => useDisclosure());

    act(() => result.current.toggle());
    expect(result.current.isOpen).toBe(true);

    act(() => result.current.toggle());
    expect(result.current.isOpen).toBe(false);
  });

  it('should respect defaultOpen', () => {
    const { result } = renderHook(() => useDisclosure(true));

    expect(result.current.isOpen).toBe(true);
  });
});
```

## Test de hook de données avec MSW

```typescript
import { describe, it, expect } from 'vitest';
import { renderHook, waitFor } from '@testing-library/react';
import { http, HttpResponse } from 'msw';
import { server } from '../../../test/mswServer';
import { useKycReviewList } from './useKycReviewList';

describe('useKycReviewList', () => {
  it('should return reviews on success', async () => {
    server.use(
      http.get('*/kyc-reviews', () =>
        HttpResponse.json([
          { id: '1', name: 'Review 1', status: 'active' },
        ])
      )
    );

    const { result } = renderHook(() => useKycReviewList());

    // Initialement en loading
    expect(result.current.isLoading).toBe(true);

    await waitFor(() => {
      expect(result.current.isLoading).toBe(false);
    });

    expect(result.current.data).toHaveLength(1);
    expect(result.current.data?.[0].name).toBe('Review 1');
    expect(result.current.error).toBeNull();
  });

  it('should return error on failure', async () => {
    server.use(
      http.get('*/kyc-reviews', () =>
        HttpResponse.json(
          { message: 'Server error' },
          { status: 500 }
        )
      )
    );

    const { result } = renderHook(() => useKycReviewList());

    await waitFor(() => {
      expect(result.current.isLoading).toBe(false);
    });

    expect(result.current.error).not.toBeNull();
    expect(result.current.data).toBeUndefined();
  });
});
```

## Test de hook avec paramètres changeants

```typescript
it('should refetch when filters change', async () => {
  server.use(
    http.get('*/kyc-reviews', ({ request }) => {
      const url = new URL(request.url);
      const status = url.searchParams.get('status');
      return HttpResponse.json(
        status === 'active'
          ? [{ id: '1', name: 'Active', status: 'active' }]
          : [{ id: '2', name: 'Closed', status: 'closed' }]
      );
    })
  );

  const { result, rerender } = renderHook(
    ({ filters }) => useKycReviewList(filters),
    { initialProps: { filters: { status: 'active' } } }
  );

  await waitFor(() => {
    expect(result.current.data?.[0].name).toBe('Active');
  });

  rerender({ filters: { status: 'closed' } });

  await waitFor(() => {
    expect(result.current.data?.[0].name).toBe('Closed');
  });
});
```

## Règles

- `renderHook` pour tester les hooks isolément
- `act()` pour wrapper les appels qui modifient le state synchrone
- `waitFor` pour les opérations async (data fetching)
- MSW pour mocker les appels API (pas de mock de fetch direct)
- Optional chaining (`data?.`) au lieu de non-null assertions (`data!`)
- Tester les cas : success, error, loading, paramètres changeants

## Test de hook avec renderHook (basique)

```typescript
import { renderHook, waitFor } from '@testing-library/react';

describe('useKycReviewList', () => {
  it('should fetch reviews on mount', async () => {
    const { result } = renderHook(() => useKycReviewList());

    await waitFor(() => {
      expect(result.current.data).toHaveLength(3);
    });
  });
});
```

## Test Zustand stores

Reinitialiser le store entre chaque test pour l'isolation :

```typescript
import { sessionStore } from '@acme/core-ui';

afterEach(() => {
  sessionStore.setState(sessionStore.getInitialState());
});

it('should update tenant', () => {
  sessionStore.getState().setActiveTenantId('tenant-1');
  expect(sessionStore.getState().activeTenantId).toBe('tenant-1');
});
```

### Règles Zustand

- Toujours reset le store dans `afterEach` via `store.setState(store.getInitialState())`
- Tester via `store.getState()` pour lire et `store.getState().action()` pour agir
- Ne pas mocker le store — tester le vrai store pour les tests unitaires
- Pour les tests de composants, le store réel est utilisé (pas de mock)
