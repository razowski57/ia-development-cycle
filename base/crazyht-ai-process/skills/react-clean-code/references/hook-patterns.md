# Patterns — Hooks Custom

## Utilitaire partagé

```typescript
// libraries/core-ui/src/utils/searchParams.ts
export function toSearchParams(params?: Record<string, unknown>): string {
  if (!params) return '';
  const entries = Object.entries(params)
    .filter(([, v]) => v !== undefined && v !== null)
    .map(([k, v]) => [k, String(v)]);
  return new URLSearchParams(entries).toString();
}
```

## Hook de données (fetch wrapper)

```typescript
import { useState, useEffect } from 'react';
import { apiClient, ApiError, toSearchParams } from '@acme/core-ui';
import type { KycReviewSummary, ReviewFilters } from '../types/kycReview.types';

export function useKycReviewList(filters?: ReviewFilters) {
  const [data, setData] = useState<KycReviewSummary[]>();
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<ApiError | null>(null);

  // Calculer le querystring hors de l'effect pour que seul `qs` soit dans le dep array.
  // Cela évite le warning exhaustive-deps (filters est un objet instable).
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
      .then((result) => { if (!controller.signal.aborted) setData(result); })
      .catch((err: unknown) => {
        if (controller.signal.aborted) return;
        setError(err instanceof ApiError ? err : new ApiError(500, String(err)));
      })
      .finally(() => { if (!controller.signal.aborted) setIsLoading(false); });

    return () => controller.abort();
  }, [qs]); // qs est un string primitif — stable si les filtres ne changent pas

  return { data, isLoading, error };
}
```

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
      .then((result) => { if (!controller.signal.aborted) setData(result); })
      .catch((err: unknown) => {
        if (controller.signal.aborted) return;
        setError(err instanceof ApiError ? err : new ApiError(500, String(err)));
      })
      .finally(() => { if (!controller.signal.aborted) setIsLoading(false); });

    return () => controller.abort();
  }, [reviewId]);

  return { data, isLoading, error };
}
```

## Hook de mutations

```typescript
import { useState } from 'react';
import { apiClient, ApiError } from '@acme/core-ui';
import type { CreateReviewRequest } from '../types/kycReview.types';

export function useKycReviewMutations() {
  const [isPending, setIsPending] = useState(false);
  const [error, setError] = useState<ApiError | null>(null);

  const create = async (data: CreateReviewRequest): Promise<{ id: string }> => {
    setIsPending(true);
    setError(null);
    try {
      return await apiClient<{ id: string }>('/kyc-reviews', {
        method: 'POST',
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

  return { create, isPending, error };
}
```

## Hook de logique UI

```typescript
import { useState, useCallback } from 'react';

export function useDisclosure(defaultOpen = false) {
  const [isOpen, setIsOpen] = useState(defaultOpen);

  const open = useCallback(() => setIsOpen(true), []);
  const close = useCallback(() => setIsOpen(false), []);
  const toggle = useCallback(() => setIsOpen(prev => !prev), []);

  return { isOpen, open, close, toggle };
}
```

## Hook avec cleanup

```typescript
import { useState, useEffect } from 'react';

export function useDebounce<T>(value: T, delay: number): T {
  const [debouncedValue, setDebouncedValue] = useState(value);

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);

  return debouncedValue;
}
```

## Règles

- 1 hook par fichier, nommé `use{Name}`
- Les hooks de données encapsulent `apiClient` + useState + useEffect
- `toSearchParams` importé depuis `@acme/core-ui` (pas de fonction inline non définie)
- Cleanup avec `AbortController` dans les useEffect de fetch — annule réellement la requête HTTP au démontage
- Reset error ET data au début de chaque fetch (`setError(null)`, `setData(undefined)`)
- Catch avec `err: unknown` — instanceof check avant d'accéder aux propriétés
- **Dépendances useEffect** : ne jamais passer un objet directement — dériver un string primitif hors du effect (ex: `toSearchParams(filters)`) et l'utiliser comme dépendance
- Pas d'appels fetch directs dans les composants — toujours via un hook
- Les hooks custom retournent des objets nommés : `{ data, isLoading, error }`
