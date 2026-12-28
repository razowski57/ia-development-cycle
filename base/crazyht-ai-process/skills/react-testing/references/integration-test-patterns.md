# Patterns — Tests d'intégration (MSW)

## Setup MSW

```typescript
// test/mswServer.ts
import { setupServer } from 'msw/node';

export const server = setupServer();
```

```typescript
// test/setup.ts (vitest setup file, référencé dans vitest.config.ts → setupFiles)
import { beforeAll, afterEach, afterAll } from 'vitest';
import '@testing-library/jest-dom/vitest';
import { server } from './mswServer';

beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));
afterEach(() => server.resetHandlers());
afterAll(() => server.close());
```

## Test d'intégration complet (composant + hook + API)

```typescript
import type { ReactElement } from 'react';
import { describe, it, expect, beforeEach } from 'vitest';
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Routes, Route } from 'react-router-dom';
import { http, HttpResponse } from 'msw';
import { server } from '../../../test/mswServer';
import { KycReviewList } from '../components/KycReviewList';

const mockReviews = [
  { id: '1', name: 'Review KYC 2024', status: 'active' },
  { id: '2', name: 'Review Legacy', status: 'closed' },
];

// Helper pour wrapper les composants avec les providers nécessaires.
// Inclut MemoryRouter + Routes pour que la navigation fonctionne dans les tests.
function renderWithProviders(ui: ReactElement) {
  return render(
    <MemoryRouter>
      <Routes>
        <Route path="*" element={ui} />
      </Routes>
    </MemoryRouter>
  );
}

describe('KycReviewList integration', () => {
  beforeEach(() => {
    server.use(
      http.get('*/kyc-reviews', () =>
        HttpResponse.json(mockReviews)
      )
    );
  });

  it('should fetch and display reviews', async () => {
    renderWithProviders(<KycReviewList />);

    // Loading state
    expect(screen.getByRole('status')).toBeInTheDocument();

    // Success state
    await waitFor(() => {
      expect(screen.getByText('Review KYC 2024')).toBeInTheDocument();
    });
    expect(screen.getByText('Review Legacy')).toBeInTheDocument();
  });

  it('should filter reviews', async () => {
    const user = userEvent.setup();
    renderWithProviders(<KycReviewList />);

    await waitFor(() => {
      expect(screen.getByText('Review KYC 2024')).toBeInTheDocument();
    });

    // Filtrer par statut
    await user.click(screen.getByRole('combobox', { name: /statut/i }));
    await user.click(screen.getByRole('option', { name: /actif/i }));

    await waitFor(() => {
      expect(screen.queryByText('Review Legacy')).not.toBeInTheDocument();
    });
  });
});
```

## Test de soumission de formulaire

```typescript
// Imports additionnels pour ce snippet (s'ajoutent au bloc précédent)
import { CreateKycReviewPage } from '../pages/CreateKycReviewPage';

describe('CreateKycReview integration', () => {
  it('should create a review and redirect', async () => {
    server.use(
      http.post('*/kyc-reviews', async ({ request }) => {
        const body = await request.json();
        return HttpResponse.json({ id: 'new-id' }, { status: 201 });
      })
    );

    const user = userEvent.setup();
    renderWithProviders(<CreateKycReviewPage />);

    await user.type(
      screen.getByLabelText(/nom/i),
      'Nouvelle review'
    );

    await user.click(screen.getByRole('button', { name: /sauvegarder/i }));

    // Vérifier que la soumission a réussi (le composant affiche un message de succès
    // ou redirige — le comportement exact dépend de l'implémentation)
    await waitFor(() => {
      expect(screen.queryByText(/nouvelle review/i)).not.toBeInTheDocument();
    });
  });

  it('should display validation errors', async () => {
    const user = userEvent.setup();
    renderWithProviders(<CreateKycReviewPage />);

    // Submit sans remplir
    await user.click(screen.getByRole('button', { name: /sauvegarder/i }));

    await waitFor(() => {
      expect(screen.getByText(/le nom est requis/i)).toBeInTheDocument();
    });
  });
});
```

## Règles

- MSW pour mocker les APIs (intercept au niveau réseau, pas fetch)
- `server.use()` dans `beforeEach` ou dans le test pour les handlers spécifiques
- `server.resetHandlers()` dans `afterEach` pour nettoyer
- `onUnhandledRequest: 'error'` pour détecter les appels non mockés
- Tester le flux complet : loading → rendu → interaction → résultat
