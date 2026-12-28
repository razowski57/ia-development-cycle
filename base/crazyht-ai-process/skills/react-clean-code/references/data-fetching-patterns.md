# Patterns — Data Fetching

## Principe : custom hooks avec fetch API

Le data fetching utilise des hooks custom avec l'API `fetch` native. Pas de librairie de data fetching (pas de TanStack Query, pas de SWR).

## API client centralisé

```typescript
// libraries/core-ui/src/api/apiClient.ts
const API_BASE = import.meta.env.VITE_API_URL ?? '';

export async function apiClient<T>(
  path: string,
  options?: RequestInit
): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options?.headers,
    },
  });

  if (!response.ok) {
    const body = await response.json().catch(() => ({ message: 'Request failed' }));
    throw new ApiError(response.status, body.message ?? 'Request failed');
  }

  // Gérer les réponses sans body (204 No Content)
  const contentLength = response.headers.get('content-length');
  if (response.status === 204 || contentLength === '0') {
    return undefined as T;
  }

  return response.json();
}

export class ApiError extends Error {
  constructor(
    public readonly status: number,
    message: string
  ) {
    super(message);
    this.name = 'ApiError';
  }
}
```

> `apiClient` et `ApiError` sont exportés depuis `@acme/core-ui`. Tous les hooks les importent depuis cette librairie.

> **Note** : le `apiClient` ci-dessus est une version simplifiée pour illustration. Dans le vrai codebase, `HttpClient` (depuis `core-ui`) gère automatiquement l'injection du token auth (Keycloak), le header tenant et l'Accept-Language.

## Hook de fetch (lecture)

```typescript
import { useState, useEffect } from 'react';
import { apiClient, ApiError, toSearchParams } from '@acme/core-ui';
import type { KycReviewSummary, ReviewFilters } from '../types/kycReview.types';

export function useKycReviewList(filters?: ReviewFilters) {
  const [data, setData] = useState<KycReviewSummary[]>();
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<ApiError | null>(null);

  // Calculer le querystring hors de l'effect pour que le dep array ne contienne
  // qu'un string primitif (stable si les filtres ne changent pas).
  const qs = toSearchParams(filters);

  useEffect(() => {
    const controller = new AbortController();
    setIsLoading(true);
    setError(null);
    setData(undefined);

    apiClient<KycReviewSummary[]>(
      qs ? `/kyc-reviews?${qs}` : '/kyc-reviews',
      { signal: controller.signal }
    )
      .then((result) => {
        if (!controller.signal.aborted) setData(result);
      })
      .catch((err: unknown) => {
        if (controller.signal.aborted) return;
        setError(err instanceof ApiError ? err : new ApiError(500, String(err)));
      })
      .finally(() => {
        if (!controller.signal.aborted) setIsLoading(false);
      });

    return () => controller.abort();
  }, [qs]); // qs est un string primitif — stable si les filtres ne changent pas

  return { data, isLoading, error };
}
```

## Hook de fetch (détail par id)

```typescript
import { useState, useEffect } from 'react';
import { apiClient, ApiError } from '@acme/core-ui';
import type { KycReviewDetail } from '../types/kycReview.types';

export function useKycReviewDetail(reviewId: string | undefined) {
  const [data, setData] = useState<KycReviewDetail>();
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<ApiError | null>(null);

  useEffect(() => {
    if (!reviewId) return;

    const controller = new AbortController();
    setIsLoading(true);
    setError(null);
    setData(undefined);

    apiClient<KycReviewDetail>(
      `/kyc-reviews/${reviewId}`,
      { signal: controller.signal }
    )
      .then((result) => {
        if (!controller.signal.aborted) setData(result);
      })
      .catch((err: unknown) => {
        if (controller.signal.aborted) return;
        setError(err instanceof ApiError ? err : new ApiError(500, String(err)));
      })
      .finally(() => {
        if (!controller.signal.aborted) setIsLoading(false);
      });

    return () => controller.abort();
  }, [reviewId]);

  return { data, isLoading, error };
}
```

## Hook de mutations

```typescript
import { useState } from 'react';
import { apiClient, ApiError } from '@acme/core-ui';
import type { CreateReviewRequest, UpdateReviewRequest } from '../types/kycReview.types';

export function useKycReviewMutations() {
  const [isPending, setIsPending] = useState(false);
  const [error, setError] = useState<ApiError | null>(null);

  const create = async (data: CreateReviewRequest) => {
    setIsPending(true);
    setError(null);
    try {
      const result = await apiClient<{ id: string }>('/kyc-reviews', {
        method: 'POST',
        body: JSON.stringify(data),
      });
      return result;
    } catch (err: unknown) {
      const apiError = err instanceof ApiError ? err : new ApiError(500, String(err));
      setError(apiError);
      throw apiError;
    } finally {
      setIsPending(false);
    }
  };

  const update = async (id: string, data: UpdateReviewRequest) => {
    setIsPending(true);
    setError(null);
    try {
      await apiClient<void>(`/kyc-reviews/${id}`, {
        method: 'PUT',
        body: JSON.stringify(data),
      });
    } catch (err: unknown) {
      const apiError = err instanceof ApiError ? err : new ApiError(500, String(err));
      setError(apiError);
      throw apiError;
    } finally {
      setIsPending(false);
    }
  };

  return { create, update, isPending, error };
}
```

## Règles

- `apiClient`, `ApiError` et `toSearchParams` centralisés dans `@acme/core-ui`
- Cleanup dans useEffect via `AbortController` — annule réellement la requête HTTP au démontage (unmount)
- Reset error ET data au début de chaque fetch (`setError(null)`, `setData(undefined)`)
- Catch avec `err: unknown` — instanceof check avant d'accéder aux propriétés
- **Dépendances useEffect** : dériver un string primitif hors du effect (ex: `toSearchParams(filters)`) et l'utiliser comme dépendance — compatible exhaustive-deps
- Le hook gère loading/error/data — le composant ne fait que consommer
- Pas d'appels fetch directs dans les composants — toujours via un hook
- Tous les imports explicites (types, apiClient, ApiError)
