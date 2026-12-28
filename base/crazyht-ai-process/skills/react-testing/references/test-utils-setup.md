# Setup — Custom render wrapper & mocks typés

## renderWithProviders

Créer un `renderWithProviders` qui wrappe les providers nécessaires (i18n, router, theme) :

```typescript
// test-utils.tsx
import type { ReactElement, ReactNode } from 'react';

import { render, type RenderOptions } from '@testing-library/react';
import { I18nextProvider } from 'react-i18next';
import { MemoryRouter } from 'react-router-dom';

import i18nForTests from './i18n-test-config';

function AllProviders({ children }: { children: ReactNode }) {
  return (
    <MemoryRouter>
      <I18nextProvider i18n={i18nForTests}>
        {children}
      </I18nextProvider>
    </MemoryRouter>
  );
}

export function renderWithProviders(
  ui: ReactElement,
  options?: Omit<RenderOptions, 'wrapper'>,
) {
  return render(ui, { wrapper: AllProviders, ...options });
}
```

Utiliser `renderWithProviders` au lieu de `render` dans tous les tests de composants qui dépendent de i18n ou du router.

## Mocks typés Vitest

Toujours typer les mocks :

```typescript
const onSubmit = vi.fn<(data: CreateCampaignCommand) => void>();
const fetchData = vi.fn<() => Promise<Campaign[]>>().mockResolvedValue([]);
```

## Règles

- `renderWithProviders` est le render par défaut pour tout composant qui utilise i18n ou le router
- Ajouter des providers au wrapper selon les besoins du projet (theme, etc.)
- Toujours typer `vi.fn()` avec la signature de la fonction mockée
- Ne jamais utiliser `vi.fn()` sans type pour les callbacks passés en props
