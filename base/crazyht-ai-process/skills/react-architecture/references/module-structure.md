# Structure d'un Module Feature

## Vue d'ensemble

Un module feature encapsule tout le code lié à une feature métier.

## Structure complète

```
modules/{feature}/
├── {feature}-ui/
│   ├── package.json
│   ├── tsconfig.json
│   ├── __e2e__/                     # Tests e2e Playwright (hors src/)
│   │   └── {feature}.e2e.ts
│   └── src/
│       ├── components/
│       │   ├── {Feature}List/
│       │   │   ├── {Feature}List.tsx
│       │   │   ├── {Feature}List.test.tsx
│       │   │   ├── {Feature}ListItem.tsx
│       │   │   └── index.ts
│       │   ├── {Feature}Detail/
│       │   │   ├── {Feature}Detail.tsx
│       │   │   ├── {Feature}Detail.test.tsx
│       │   │   └── index.ts
│       │   └── {Feature}Form/
│       │       ├── {Feature}Form.tsx
│       │       ├── {Feature}Form.test.tsx
│       │       └── index.ts
│       ├── hooks/
│       │   ├── use{Feature}List.ts
│       │   ├── use{Feature}Detail.ts
│       │   └── use{Feature}Mutations.ts
│       ├── pages/
│       │   ├── {Feature}ListPage.tsx
│       │   └── {Feature}DetailPage.tsx
│       ├── routes/
│       │   └── {feature}.routes.tsx
│       ├── i18n/
│       │   ├── fr.json
│       │   └── en.json
│       └── index.ts             # Barrel: pages + routes exportés
│
└── {feature}-shared/
    ├── package.json
    ├── tsconfig.json
    └── src/
        ├── types/
        │   ├── {feature}.types.ts
        │   └── {feature}.api.ts   # Types API (requêtes/réponses)
        ├── constants/
        │   └── {feature}.constants.ts
        ├── utils/
        │   └── {feature}.utils.ts
        └── index.ts             # Barrel export
```

## Conventions

### Nommage des fichiers

| Type | Convention | Exemple |
|------|-----------|---------|
| Composant | PascalCase | `KycReviewList.tsx` |
| Hook | camelCase avec `use` | `useKycReviewList.ts` |
| Page | PascalCase + `Page` | `KycReviewListPage.tsx` |
| Types | camelCase + `.types.ts` | `kycReview.types.ts` |
| Constants | camelCase + `.constants.ts` | `kycReview.constants.ts` |
| Routes | camelCase + `.routes.tsx` | `kycReview.routes.tsx` |
| Tests | même nom + `.test.tsx` | `KycReviewList.test.tsx` |
| i18n | code langue | `fr.json`, `en.json` |

### Barrel exports (index.ts)

Chaque composant a un `index.ts` qui réexporte :

```typescript
// components/KycReviewList/index.ts
export { KycReviewList } from './KycReviewList';
export type { KycReviewListProps } from './KycReviewList';
```

Le module exporte ses pages et routes :

```typescript
// src/index.ts
export { KycReviewListPage } from './pages/KycReviewListPage';
export { KycReviewDetailPage } from './pages/KycReviewDetailPage';
export { KycCampaignsRoutes } from './routes/kycCampaigns.routes';
```

## Quand créer un nouveau module

Créer un nouveau module quand :
- La feature a ses propres pages/écrans
- Elle a des types et une logique propres
- Elle peut évoluer indépendamment

NE PAS créer un module pour :
- Un composant UI réutilisable → `libraries/core-ui/`
- Une page simple sans logique → `apps/portal/src/pages/`
- Un utilitaire générique → `libraries/`

## Communication cross-module

Les modules sont isolés et **ne s'importent jamais directement** entre eux. La communication passe par `core-ui` :

- **Session store** (Zustand vanilla) dans `core-ui/src/lib/session/` : auth token, tenant actif, langue
- **AppConfig** dans `core-ui/src/lib/app-config/` : URLs API par module
- **Module registry** dans `apps/portal/src/modules-metadata.ts` : chaque module déclare ses routes, menu items, permissions. Le portal shell lazy-load les modules via dynamic imports

Pas d'event bus ni de pub/sub cross-module. Si un nouveau besoin de communication apparaît, utiliser un Zustand store partagé dans `core-ui` (ex: `useNotificationStore` pour les toasts cross-module).
