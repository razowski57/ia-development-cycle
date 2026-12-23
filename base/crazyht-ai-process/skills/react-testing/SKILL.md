---
name: react-testing
description: Générer des tests React/TypeScript propres et structurés (composants, hooks, intégration, e2e) avec Vitest, React Testing Library et Playwright. Utilise ce skill dès qu'un utilisateur veut écrire des tests frontend, tester un composant, un hook, une page, ou vérifier un parcours utilisateur. Se déclenche aussi pour "tester le composant", "ajouter des tests React", "test e2e", "Vitest", "Playwright", "RTL".
---

# React Testing

Skill de génération de tests React/TypeScript conformes aux conventions de la stack.

## Stack de test

| Outil | Usage |
|-------|-------|
| **Vitest** | Test runner (compatible Jest API, natif Vite) |
| **React Testing Library (RTL)** | Rendu et interaction composants |
| **@testing-library/user-event** | Simulation interactions utilisateur |
| **MSW 2.x** | Mock des APIs HTTP (`http.get()`, `HttpResponse.json()`) |
| **Playwright** | Tests e2e — géré par une autre équipe, hors scope |

## Philosophie

**Tester le comportement, pas l'implémentation.**

- Tester ce que l'utilisateur voit et fait (texte, clics, navigation)
- NE PAS tester les détails d'implémentation (state interne, lifecycle, re-renders)
- Requêtes RTL par rôle/label (pas par className ou data-testid sauf dernier recours)

## Organisation

```
modules/{feature}/{feature}-ui/
├── __e2e__/                              # Tests e2e (à la racine du module)
│   └── kycReview.e2e.ts
└── src/
    ├── components/
    │   └── KycReviewList/
    │       ├── KycReviewList.tsx
    │       └── KycReviewList.test.tsx    # Co-localisé avec le composant
    └── hooks/
        ├── useKycReviewList.ts
        └── useKycReviewList.test.ts      # Co-localisé avec le hook
```

### Co-location

- Le test est **à côté** du fichier testé (pas dans un dossier `__tests__/` séparé)
- Même nom + `.test.tsx` ou `.test.ts`
- Les tests e2e sont dans `__e2e__/` à la racine du module

## Patterns de test

| Type | Référence |
|------|-----------|
| Test de composant | `references/component-test-patterns.md` |
| Test de hook + Zustand stores | `references/hook-test-patterns.md` |
| Test d'intégration (MSW) | `references/integration-test-patterns.md` |
| Test e2e (Playwright) | `references/e2e-test-patterns.md` |
| Custom render + mocks typés | `references/test-utils-setup.md` |
| MSW 2.x setup & handlers | `references/msw-setup-patterns.md` |
| Formulaires RHF + Zod | `references/form-test-patterns.md` |
| Auth / Keycloak mock | `references/auth-test-patterns.md` |

## Conventions

### Structure describe/it

`describe('Component')` > `describe('when X')` > `it('should Y')`. Couvrir systématiquement : `when reviews exist`, `when no reviews`, `when loading`, `when error`.

### Queries RTL (ordre de priorité)

1. **`getByRole`** — boutons, liens, inputs (meilleur pour l'a11y)
2. **`getByLabelText`** — inputs de formulaire
3. **`getByText`** — texte visible
4. **`getByDisplayValue`** — vérifier l'état d'un champ de formulaire
5. **`getByPlaceholderText`** — inputs sans label
6. **`findBy*`** — variantes async (contenu chargé dynamiquement)
7. **`getByTestId`** — dernier recours uniquement

### user-event vs fireEvent

Toujours `user-event` (simule un vrai utilisateur) : `userEvent.setup()` puis `await user.click()` / `await user.type()`.

## Ce qu'il faut tester / ne pas tester

### Toujours tester
- Rendu conditionnel (loading, error, empty, success)
- Interactions utilisateur (click, submit, navigation)
- Validation de formulaires
- Hooks custom avec logique

### Ne pas tester
- Styles CSS / classes Tailwind
- Composants shadcn/ui (déjà testés)
- Détails d'implémentation (useState, re-renders)
- Snapshots (fragiles — sauf `toMatchInlineSnapshot()` pour messages Zod)

## Test isolation

- Chaque fichier de test doit être exécutable indépendamment
- **Zustand** : reset le store dans `afterEach` — voir `references/hook-test-patterns.md`
- **MSW** : `server.resetHandlers()` dans `afterEach` — voir `references/msw-setup-patterns.md`
- **i18n** : utiliser une instance i18n dédiée aux tests (pas l'instance de prod)
- **Timers** : `vi.useFakeTimers()` / `vi.useRealTimers()` si le code dépend du temps

## Pyramide recommandée

| Niveau | Ratio | Focus |
|--------|-------|-------|
| **Unit** | ~70% | Hooks custom, utils, logique pure, Zustand stores |
| **Integration** | ~30% | Composants + MSW, formulaires, navigation |
| **E2E** | — | Géré par une autre équipe (Playwright) |

## Rationalisations courantes (excuse → réfutation)

La pression d'instruction (« va vite », « ça rend, ça suffit », « le cas d'erreur est
trivial ») ne lève jamais ces règles. Quand tu t'entends formuler une de ces excuses,
**arrête-toi** :

| Excuse | Réfutation |
|--------|-----------|
| « Je teste que le composant rend, c'est suffisant » | Un `render()` sans interaction ni assertion sur le comportement ne prouve rien — ça vérifie juste que ça ne crashe pas. Teste ce que l'utilisateur **voit et fait** : clic, saisie, navigation. |
| « L'état loading/error est trivial, je teste le succès » | Loading et error sont les états où l'utilisateur galère le plus. `when loading` et `when error` sont **obligatoires** dans le describe — pas optionnels. |
| « Je vérifie les appels de fonction interne / le state » | C'est du test d'implémentation : il casse à chaque refactor sain. Teste l'**effet observable** dans le DOM, pas `useState` ni les re-renders. |
| « `getByTestId` est plus rapide à écrire » | `getByTestId` est le **dernier recours**. Une query par rôle/label teste aussi l'a11y. Si tu ne trouves pas par rôle, c'est souvent un vrai problème d'accessibilité. |
| « Je mocke le composant enfant, plus simple » | Sur-mocker fait passer un test qui ne teste plus rien de réel. Mocke la **frontière réseau** (MSW), pas tes propres composants. |
| « `fireEvent` marche, pas besoin de `user-event` » | `fireEvent` ne simule pas un vrai utilisateur (focus, clavier, événements composés). `userEvent.setup()` + `await user.click()` reflète l'usage réel. |

## Red flags (signaux d'alarme — t'arrêter et corriger)

- Un test qui fait `render()` puis **aucune** assertion sur le comportement observable.
- Un composant à états multiples dont seul le cas **succès** est testé (loading/error/empty manquants).
- Des queries par `className`, `data-testid` ou structure DOM au lieu de rôle/label.
- Des assertions sur `useState`, le nombre de renders, ou des appels internes.
- Le composant enfant réel remplacé par un mock alors qu'on pouvait le rendre.
- `fireEvent` là où une interraction utilisateur réelle (`user-event`) est attendue.
- Tu présentes la suite comme « complète » sans lister les états **non** couverts.

## Vérification (preuves exigées avant de dire « fait »)

Ne conclus pas tant que tu ne peux pas affirmer, preuves à l'appui :

1. **Chaque état de rendu** (success, loading, error, empty) du composant a un `it` qui l'exerce.
2. Au moins **une interaction utilisateur** réelle est testée via `user-event` (pas `fireEvent`).
3. Les assertions portent sur le **DOM observable**, pas sur l'implémentation interne.
4. Les queries suivent l'ordre de priorité (rôle/label avant `getByTestId`).
5. **Ce qui n'est PAS testé est listé explicitement**, avec la raison — jamais de
   troncature silencieuse (cohérent avec la doctrine « en cas de doute, demande »).
