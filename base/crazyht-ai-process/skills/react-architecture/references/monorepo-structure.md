# Organisation du Monorepo

## Structure racine

```
Frontend/
├── package.json                 # Root: workspaces, scripts globaux
├── tsconfig.base.json           # Config TS partagée
├── eslint.config.js             # ESLint flat config
├── .prettierrc                  # Prettier config
├── apps/                        # Applications déployables
├── libraries/                   # Librairies partagées
└── modules/                     # Modules feature
```

## npm workspaces

Le `package.json` racine déclare les workspaces :

```json
{
  "workspaces": [
    "apps/*",
    "libraries/*",
    "modules/*/*"
  ]
}
```

> **Note** : le glob `"modules/*/*"` inclut automatiquement tous les packages dans les sous-dossiers de modules (ex: `modules/kyc-campaigns/kyc-campaigns-ui`, `modules/kyc-campaigns/kyc-campaigns-shared`). La convention de nommage des dossiers garantit que seuls les packages valides sont inclus.

### Conventions de nommage des packages

| Type | Convention | Exemple |
|------|-----------|---------|
| App | `@{org}/{app-name}` | `@acme/portal` |
| Library | `@{org}/{lib-name}` | `@acme/core-ui` |
| Module UI | `@{org}/{feature}-ui` | `@acme/kyc-campaigns-ui` |
| Module Shared | `@{org}/{feature}-shared` | `@acme/kyc-campaigns-shared` |

## apps/

Applications déployables. Chaque app est un point d'entrée avec son propre `vite.config.ts`.

```
apps/portal/
├── package.json
├── vite.config.ts
├── tsconfig.json
├── index.html
├── public/
└── src/
    ├── App.tsx                  # Root component
    ├── main.tsx                 # Entry point
    ├── auth/                    # Auth bootstrap + provider
    ├── hooks/                   # Hooks spécifiques à l'app
    ├── i18n/                    # Config i18n globale
    ├── layouts/                 # Layouts + routing principal
    ├── pages/                   # Pages de l'app (hors modules)
    └── modules-metadata.ts      # Registry des modules chargés
```

## libraries/

Composants et utilitaires partagés entre les apps et modules.

```
libraries/core-ui/
├── package.json
├── tsconfig.json
└── src/
    ├── components/              # Composants UI (shadcn/ui customisés)
    │   ├── Button/
    │   ├── Dialog/
    │   ├── DataTable/
    │   └── index.ts
    ├── hooks/                   # Hooks utilitaires partagés
    ├── providers/               # Providers (Auth, Theme, etc.)
    ├── types/                   # Types partagés
    └── index.ts                 # Barrel export
```

### Règles pour les libraries

- Pas de dépendance vers les modules ou les apps
- Export via barrel (`index.ts`)
- Composants shadcn/ui customisés ici
- Providers globaux (Auth, Theme) ici

## modules/

Modules feature : chaque feature métier a son module.

```
modules/kyc-campaigns/
├── kyc-campaigns-ui/            # Composants, pages, hooks de la feature
│   ├── package.json
│   └── src/
└── kyc-campaigns-shared/        # Types, utils partagés
    ├── package.json
    └── src/
```

### Pourquoi séparer ui et shared ?

- `shared` peut être importé par d'autres modules ou l'app sans tirer toute l'UI
- `ui` contient les composants React, pages, hooks — dépend de `shared`
- `shared` ne dépend PAS de `ui`

## Dépendances entre packages

```
apps/portal → libraries/core-ui
           → modules/{feature}/{feature}-ui

modules/{feature}/{feature}-ui → libraries/core-ui
                                → modules/{feature}/{feature}-shared

modules/{feature}/{feature}-shared → (aucune dépendance interne)

libraries/core-ui → (aucune dépendance interne)
```

### Règles strictes

- Un module ne dépend JAMAIS d'un autre module directement
- La communication entre modules passe par l'app (routing, context, events)
- Seule `shared` peut être importé cross-module si nécessaire (types partagés)
- Les dépendances circulaires sont interdites

## Quand créer quoi

| Besoin | Où |
|--------|----|
| Nouveau composant UI générique | `libraries/core-ui/` |
| Nouvelle feature métier | `modules/{feature}/` (ui + shared) |
| Nouvelle page sans feature | `apps/portal/src/pages/` |
| Hook utilitaire générique | `libraries/core-ui/hooks/` |
| Hook spécifique à une feature | `modules/{feature}/{feature}-ui/hooks/` |
| Type partagé entre modules | `libraries/core-ui/types/` ou dédier une library |
