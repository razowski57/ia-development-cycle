# Patterns — Tests E2E (Playwright)

## Structure

```
__e2e__/
├── kycReview.e2e.ts
├── pages/                    # Page Object Model
│   └── KycReviewPage.ts
└── fixtures/
    └── testData.ts
```

## Page Object Model

```typescript
// pages/KycReviewPage.ts
import { type Page, type Locator } from '@playwright/test';

export class KycReviewPage {
  readonly page: Page;
  readonly heading: Locator;
  readonly createButton: Locator;
  readonly reviewList: Locator;
  readonly nameInput: Locator;
  readonly saveButton: Locator;

  constructor(page: Page) {
    this.page = page;
    this.heading = page.getByRole('heading', { name: /reviews/i });
    this.createButton = page.getByRole('button', { name: /créer/i });
    this.reviewList = page.getByRole('list');
    this.nameInput = page.getByLabel(/nom/i);
    this.saveButton = page.getByRole('button', { name: /sauvegarder/i });
  }

  async goto() {
    await this.page.goto('/kyc-campaigns');
  }

  async createReview(name: string) {
    await this.createButton.click();
    await this.nameInput.fill(name);
    await this.saveButton.click();
  }

  async getReviewCount() {
    return this.reviewList.getByRole('listitem').count();
  }
}
```

## Test E2E

```typescript
import { test, expect } from '@playwright/test';
import { KycReviewPage } from './pages/KycReviewPage';

test.describe('KYC Reviews', () => {
  test('should display the review list', async ({ page }) => {
    const reviewPage = new KycReviewPage(page);
    await reviewPage.goto();

    await expect(reviewPage.heading).toBeVisible();
    const count = await reviewPage.getReviewCount();
    expect(count).toBeGreaterThan(0);
  });

  test('should create a new review', async ({ page }) => {
    const reviewPage = new KycReviewPage(page);
    await reviewPage.goto();

    await reviewPage.createReview('Review E2E Test');

    // Devrait rediriger vers le détail
    await expect(page).toHaveURL(/\/kyc-campaigns\/[\w-]+/);
    await expect(
      page.getByRole('heading', { name: 'Review E2E Test' })
    ).toBeVisible();
  });

  test('should show validation error for empty name', async ({ page }) => {
    const reviewPage = new KycReviewPage(page);
    await reviewPage.goto();

    await reviewPage.createButton.click();
    await reviewPage.saveButton.click();

    await expect(
      page.getByText(/le nom est requis/i)
    ).toBeVisible();
  });
});
```

## Conventions Playwright

- **Page Object Model** : 1 classe par page/écran, encapsule les locators et actions
- **Locators** : `getByRole`, `getByLabel`, `getByText` (comme RTL, pas de CSS selectors)
- **Assertions** : `expect(locator).toBeVisible()`, `toHaveText()`, `toHaveURL()`
- **Isolation** : chaque test est indépendant (pas de dépendance d'ordre)
- **Données** : seeder les données nécessaires avant le test, nettoyer après

## Quand écrire un test e2e

- Parcours utilisateur critiques (login, CRUD principal, workflow métier)
- Intégrations multi-pages (navigation, redirections)
- Scénarios que les tests unitaires/intégration ne couvrent pas

## Règles

- Les tests e2e sont les plus lents — les réserver aux parcours critiques
- Pas de `page.waitForTimeout()` — utiliser `expect().toBeVisible()` ou `waitForURL()`
- Page Object Model obligatoire pour les pages complexes
- Tests indépendants (pas de shared state entre tests)
