---
name: react-clean-code
description: Générer du code React 19/TypeScript propre et conforme aux conventions de la stack (monorepo, shadcn/ui, Zod 4, React Hook Form, Zustand). Utilise ce skill dès qu'un utilisateur veut écrire un composant React, un hook, une page, un formulaire, ou du TypeScript frontend. Se déclenche aussi pour "créer un composant", "ajouter une page", "hook custom", "formulaire React", "refactorer du React", "implémenter un écran".
---

# React Clean Code

Skill de génération de code React/TypeScript conforme aux conventions de la stack. Ce skill **produit du code** — la conception est faite par le skill `react-architecture`.

## Prérequis

Avant de coder, toujours :
1. Lire les specs techniques du projet si elles existent (`docs/technical-specifications/`)
2. Consulter le code existant pour s'aligner sur le style en place

## Règles TypeScript critiques

- **`strict: true`** — toujours
- **Pas de `any`** — utiliser `unknown`, generics, ou type assertion justifiée
- **Pas de `!` (non-null assertion)** — utiliser du narrowing ou optional chaining
- **Discriminated unions** — pour les états (loading/error/success)
- **`as const`** — pour les constantes littérales
- **Types inférés** — ne pas annoter quand TypeScript peut inférer (variables locales, retours simples)
- **Types explicites** — sur les props, les paramètres de fonction exportés, les retours complexes

## Conventions de nommage

| Élément | Convention | Exemple |
|---------|-----------|---------|
| Composant | PascalCase | `KycReviewList` |
| Hook | camelCase + `use` | `useKycReviewList` |
| Page | PascalCase + `Page` | `KycReviewListPage` |
| Handler | `handle` + action | `handleSubmit`, `handleDelete` |
| Props callback | `on` + action | `onSubmit`, `onDelete` |
| Types/Interfaces | PascalCase | `KycReviewListProps` |
| Constants | UPPER_SNAKE_CASE | `MAX_ITEMS_PER_PAGE` |
| Fichier composant | PascalCase.tsx | `KycReviewList.tsx` |
| Fichier hook | camelCase.ts | `useKycReviewList.ts` |
| Fichier types | kebab-case-types.ts | `kyc-review-types.ts` |
| Fichier API | kebab-case.api.ts | `kyc-campaigns.api.ts` |
| Classe API | PascalCase + Api | `KycCampaignsApi` |
| Factory API | create + PascalCase + Api | `createKycCampaignsApi` |
| Store Zustand | kebab-case-store.ts | `session-store.ts` |
| Export store | camelCase | `sessionStore` |
| Hook store | use + PascalCase + Store | `useSessionStore` |
| Schema Zod | schema.ts (dans dossier domaine) | `domain/campaign/schema.ts` |
| Const schema | camelCase + Schema | `campaignStatsSchema` |
| Type inféré | PascalCase via z.infer | `CampaignStats` |

## Patterns de code

Pour chaque type de composant, lire la référence correspondante :

| Type | Référence |
|------|-----------|
| Composant UI | `references/component-patterns.md` |
| Hook custom | `references/hook-patterns.md` |
| Page | `references/page-patterns.md` |
| Formulaire | `references/form-patterns.md` |
| Data fetching (custom hooks) | `references/data-fetching-patterns.md` |

## Principes

### React 19 specifics

- **Pas de type de retour sur les composants** — le retour `ReactNode` est implicite en React 19. Ne pas écrire `: ReactNode`, `: JSX.Element` ni utiliser `React.FC<>`
- **`ref` est un prop normal** — ne plus utiliser `React.forwardRef`. Passer `ref` directement dans les props
- **`useId()`** — obligatoire pour les IDs de champs formulaire (accessibilité, SSR-safe). Pas de `id="name"` en dur
- **`satisfies`** — utiliser `as const satisfies` pour les objets de configuration typés (routes, i18n keys)

### Composition > Héritage

- Jamais de class components
- Composer via props, children, render props, compound components
- Extraire un composant quand il dépasse ~80 lignes ou a une responsabilité distincte

### Props

- Typer explicitement : `interface {Component}Props { ... }`
- Destructurer dans la signature : `function MyComp({ name, onSubmit }: MyCompProps)`
- Props optionnelles avec `?`, pas de `| undefined`
- Default values via destructuring : `{ count = 0 }`
- Pas de prop spreading aveugle (`{...props}`) sauf composants wrapper typés avec `ComponentPropsWithoutRef<"div">`
- `ref` est un prop normal en React 19 — utiliser `ComponentPropsWithRef` pour les wrapper components qui forwarded ref

### Hooks

- Respecter les rules of hooks (pas de hooks conditionnels)
- Extraire la logique dans des hooks custom dès que réutilisable
- Séparer les concerns : 1 hook = 1 responsabilité
- Les hooks custom retournent des objets nommés (pas de tuples sauf pour 2 valeurs)

### Gestion des états

```typescript
// Discriminated union pour les états async
type AsyncState<T> =
  | { status: 'idle' }
  | { status: 'loading' }
  | { status: 'success'; data: T }
  | { status: 'error'; error: Error };
```

- Local state (`useState`) par défaut
- Custom hooks + fetch pour le server state
- Hooks custom pour le data fetching (pas de fetch dans les composants)

### Gestion d'erreurs

- `ErrorBoundary` pour les erreurs de rendu
- Fallback UI explicite pour les états error/empty/loading
- Pas de `try/catch` silencieux — toujours logger ou afficher l'erreur

### Performance

- `React.memo` seulement si profiling montre un problème
- `useMemo` / `useCallback` seulement quand nécessaire (dépendance de useEffect, prop de composant memoized)
- Ne PAS optimiser prématurément

### Accessibilité (a11y)

- HTML sémantique (`button`, `nav`, `main`, `article` — pas de `div` pour tout)
- `aria-label` quand le texte visuel ne suffit pas
- Keyboard navigation (focus management, tabIndex)
- Les composants shadcn/ui gèrent déjà l'a11y — ne pas le casser

### i18n

- Toutes les strings utilisateur dans les fichiers de traduction
- Namespace par module : `useTranslation('{feature}')`
- Clés descriptives : `kycReview.list.emptyState` pas `msg1`
- Pas de concaténation de strings traduites

### Import ordering

L'ordre des imports est enforced par ESLint (`eslint-plugin-import`) :

1. **builtin** (node:path, etc.)
2. **external** — React en premier (`react`, `react-dom`), puis les autres libs
3. **internal** — packages monorepo (`@acme/*`)
4. **parent / sibling / index** — imports relatifs
5. **type** — imports de types

Newline obligatoire entre chaque groupe. Tri alphabétique dans chaque groupe.

### Tailwind CSS conventions

- **`cn()` utility** (de shadcn/ui) pour les classes conditionnelles : `cn("base-class", isActive && "active-class")`
- Pas de `className` dynamique avec template literals — toujours `cn()`
- Utiliser les classes Tailwind directement, pas de fichiers CSS custom sauf cas exceptionnel

### Data fetching

- **`AbortController`** obligatoire dans les hooks de data fetching pour annuler les requêtes au unmount
- Le `useFetch` de `core-ui` gère déjà l'AbortController, le cache et le retry — préférer ce hook
- Data fetching toujours dans un hook custom, jamais directement dans un composant

### Lazy loading

- `React.lazy()` + `<Suspense>` pour les modules chargés dynamiquement
- Les modules sont lazy-loadés via le module registry dans `apps/portal/`
- Les composants lourds (éditeurs, graphiques) peuvent aussi être lazy-loadés individuellement

### Barrel exports

- `index.ts` pour l'API publique de chaque dossier
- N'exporter que ce qui doit être consommé de l'extérieur
- Les composants internes (sous-composants d'un compound component) ne sont PAS exportés
- Attention aux circular dependencies : limiter la profondeur des re-exports

### `key` prop

- Utiliser des IDs stables (entity ID, unique key) — jamais l'index du tableau sauf pour des listes statiques
- Utiliser `key` pour forcer un re-mount quand l'identité change (ex: `<Form key={entityId} />` pour reset)

## Checklist qualité

### TypeScript
- [ ] Pas de `any`
- [ ] Props typées avec interface dédiée
- [ ] Discriminated unions pour les états async
- [ ] Types explicites sur les exports

### Composant
- [ ] Functional component (pas de class)
- [ ] Props destructurées dans la signature
- [ ] Nommage conforme (PascalCase)
- [ ] Taille raisonnable (< 80 lignes, extraire sinon)

### Qualité
- [ ] Data fetching dans des hooks custom (pas de fetch dans les composants)
- [ ] Loading/error/empty states gérés
- [ ] États d'un composant transverse (vide, erreur, chargement) demandés à ce composant, pas reconstruits à côté (`references/component-patterns.md`, « État d'un composant du design system »)
- [ ] Strings dans i18n (pas de texte en dur)
- [ ] HTML sémantique + a11y
- [ ] Pas d'optimisation prématurée
