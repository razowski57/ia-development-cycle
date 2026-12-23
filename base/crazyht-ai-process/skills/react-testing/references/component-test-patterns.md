# Patterns — Tests de composants

## Setup Vitest requis

```typescript
// test/setup.ts (référencé dans vitest.config.ts → setupFiles)
import '@testing-library/jest-dom/vitest';
// Active les matchers comme toBeInTheDocument(), toHaveTextContent(), etc.
```

## Test de rendu simple

```typescript
import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { KycReviewCard } from './KycReviewCard';
import type { KycReviewSummary } from '../types/kycReview.types';

describe('KycReviewCard', () => {
  const defaultReview: KycReviewSummary = {
    id: '1',
    name: 'Review de test',
    status: 'active',
  };

  const defaultProps = {
    review: defaultReview,
    onSelect: vi.fn(),
  };

  it('should display review name and status', () => {
    render(<KycReviewCard {...defaultProps} />);

    expect(screen.getByText('Review de test')).toBeInTheDocument();
    expect(screen.getByText(/active/i)).toBeInTheDocument();
  });

  it('should call onSelect when clicked', async () => {
    const user = userEvent.setup();
    render(<KycReviewCard {...defaultProps} />);

    await user.click(screen.getByRole('button'));

    expect(defaultProps.onSelect).toHaveBeenCalledWith('1');
  });
});
```

## Test avec états async (custom hook mocké)

```typescript
import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { ApiError } from '@acme/core-ui';

// Mock du hook de données
vi.mock('../hooks/useKycReviewList', () => ({
  useKycReviewList: vi.fn(),
}));

import { useKycReviewList } from '../hooks/useKycReviewList';
import { KycReviewList } from './KycReviewList';

describe('KycReviewList', () => {
  it('should display loading state', () => {
    vi.mocked(useKycReviewList).mockReturnValue({
      data: undefined,
      isLoading: true,
      error: null,
    });

    render(<KycReviewList />);

    // Vérifier le loading state via le texte ou aria-label
    expect(screen.getByRole('status')).toBeInTheDocument();
  });

  it('should display reviews when loaded', () => {
    vi.mocked(useKycReviewList).mockReturnValue({
      data: [{ id: '1', name: 'Review 1', status: 'active' }],
      isLoading: false,
      error: null,
    });

    render(<KycReviewList />);

    expect(screen.getByText('Review 1')).toBeInTheDocument();
  });

  it('should display error state', () => {
    vi.mocked(useKycReviewList).mockReturnValue({
      data: undefined,
      isLoading: false,
      error: new ApiError(500, 'Server error'),
    });

    render(<KycReviewList />);

    expect(screen.getByText(/error/i)).toBeInTheDocument();
  });
});
```

## Test avec routing

```typescript
import type { ReactElement } from 'react';
import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes, useNavigate } from 'react-router-dom';

// Composant simple pour démontrer le pattern de navigation
function NavigableItem() {
  const navigate = useNavigate();
  return (
    <button type="button" onClick={() => navigate('/reviews/1')}>
      Voir le détail
    </button>
  );
}

function renderWithRouter(
  ui: ReactElement,
  { route = '/' } = {}
) {
  return render(
    <MemoryRouter initialEntries={[route]}>
      <Routes>
        <Route path="/" element={ui} />
        <Route path="/reviews/:id" element={<div>Detail Page</div>} />
      </Routes>
    </MemoryRouter>
  );
}

describe('NavigableItem', () => {
  it('should navigate to detail page on click', async () => {
    const user = userEvent.setup();
    renderWithRouter(<NavigableItem />);

    await user.click(screen.getByRole('button', { name: /voir le détail/i }));

    expect(screen.getByText('Detail Page')).toBeInTheDocument();
  });
});
```

## Test avec i18n

```typescript
import type { ReactElement } from 'react';
import { beforeAll } from 'vitest';
import { render } from '@testing-library/react';
import i18n from 'i18next';
import { I18nextProvider, initReactI18next } from 'react-i18next';

const testI18n = i18n.createInstance();

// Initialiser i18n dans beforeAll pour garantir que c'est prêt avant les tests.
// Éviter le top-level await qui nécessite ESM + target ES2022.
beforeAll(async () => {
  await testI18n.use(initReactI18next).init({
    lng: 'fr',
    initImmediate: false,
    resources: {
      fr: {
        'kyc-campaigns': {
          'review.list.title': 'Liste des reviews',
          'review.list.empty': 'Aucune review',
        },
      },
    },
  });
});

function renderWithI18n(ui: ReactElement) {
  return render(
    <I18nextProvider i18n={testI18n}>
      {ui}
    </I18nextProvider>
  );
}
```

## Règles

- Tous les imports explicites (`vi`, `describe`, `it`, `expect` depuis vitest, `userEvent` depuis @testing-library/user-event)
- `defaultProps` en haut du describe pour les props par défaut
- `vi.fn()` pour les callbacks
- `screen.getByRole` en priorité pour les queries
- `userEvent.setup()` en début de test pour les interactions
- `await` sur toutes les interactions user-event
- jest-dom setup dans `test/setup.ts` pour les matchers
- Mock des hooks via `vi.mock` + `vi.mocked` pour les tests de composants isolés
- `ApiError` importé depuis `@acme/core-ui` quand utilisé dans les mocks
