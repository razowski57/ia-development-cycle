---
name: react-architecture
description: Concevoir l'architecture d'applications React/TypeScript en monorepo (npm workspaces, Vite). Utilise ce skill dès qu'un utilisateur veut structurer un projet React, organiser un monorepo, choisir des librairies, découper en modules, configurer le routing ou le state management. Se déclenche aussi pour "organiser le frontend", "monorepo React", "nouveau module", "choix de lib", "architecture React", "découpage composants".
---

# Architecture React

Skill de conception architecturale pour applications React/TypeScript. Ce skill **ne génère pas de code** — il conçoit, organise et documente les décisions d'architecture. Le code est produit par le skill `react-clean-code`.

## Stack technique

| Outil | Version | Usage |
|-------|---------|-------|
| **React** | 19.2+ | Framework UI |
| **TypeScript** | 5.9+ (strict) | Typage statique |
| **Vite** | 7.3+ | Build tool |
| **npm workspaces** | — | Monorepo |
| **react-router-dom** | 7.13+ | Routing |
| **shadcn/ui** | latest CLI | Composants UI (code-gen, pas un package npm) |
| **Radix UI / @base-ui/react** | 1.4+ / 1.2+ | Primitives accessibles |
| **Tailwind CSS** | 4.1+ (@tailwindcss/vite) | Styling utility-first |
| **Zod** | 4.3+ | Validation schema-first |
| **React Hook Form** | 7.71+ | Formulaires |
| **@hookform/resolvers** | 5.0+ | Bridge RHF ↔ Zod |
| **Zustand** | 5.0+ | State management client |
| **react-i18next** | 16.5+ | Internationalisation |
| **date-fns** | 4.1+ | Manipulation de dates |
| **Keycloak** | 26.2+ | Authentification SSO |
| **ESLint** | 9.39+ (flat config) | Linting |
| **Prettier** | 3.8+ | Formatting |
| **Vitest** | 4.0+ | Test runner |
| **Playwright** | 1.58+ | Tests e2e |

Pour Tailwind CSS 4, Zod 4 et les critères de sélection de libs → lire `references/library-choices.md`

## Organisation monorepo

```
Frontend/
├── apps/portal/          # Application principale (Vite entry point)
├── libraries/core-ui/    # Composants UI partagés, HttpClient, hooks, session store
├── tools/                # Plop generators (module scaffolding, OpenAPI codegen)
└── modules/{feature}/    # Modules feature (-ui + -shared par feature)
```

Pour le détail complet (workspaces, dépendances, conventions) → lire `references/monorepo-structure.md`

## Découpage applicatif

### Principe : Feature-based avec co-location

Les fichiers sont organisés par feature, pas par type technique :

```
modules/{feature}/{feature}-ui/src/
├── components/
│   ├── {Feature}List/
│   │   ├── {Feature}List.tsx
│   │   ├── {Feature}List.test.tsx
│   │   └── index.ts
│   └── {Feature}Detail/
│       ├── {Feature}Detail.tsx
│       └── index.ts
├── hooks/
│   └── use{Feature}.ts
├── pages/
│   └── {Feature}Page.tsx
├── api/
│   ├── openapi/generated/       # Classes API + Zod schemas (auto-gen via plop.openapi)
│   └── {feature}-api.ts         # Facade extends generated class
├── domain/
│   └── openapi/
│       └── schema.ts            # Zod schemas domaine (extends generated)
├── types/
│   └── {feature}.types.ts
└── i18n/
    ├── fr.json
    └── en.json
```

### Règles de découpage

- **Co-location** : composant + test + types dans le même dossier
- **Index barrels** : `index.ts` pour les exports publics de chaque dossier
- **Feature isolation** : un module ne doit pas importer directement depuis un autre module
- **Shared via libraries/** : les composants/types partagés entre modules vont dans `libraries/`

## Quand utiliser ce skill

| Besoin | Action |
|--------|--------|
| Nouveau module feature | Concevoir la structure → lire `references/module-structure.md` |
| Choix de librairie | Évaluer selon les critères → lire `references/library-choices.md` |
| Organisation du routing | Concevoir les routes → lire `references/routing-patterns.md` |
| State management | Choisir la bonne approche → lire `references/state-management.md` |
| API layer / data fetching | Comprendre le pipeline → lire `references/api-layer-architecture.md` |
| Décision d'architecture | Rédiger un ADR → utiliser `assets/templates/architecture-decision.md.tmpl` |
| Évaluer l'architecture existante | Lancer l'agent `agents/frontend-analyzer.md` |

## Conventions non négociables

- **TypeScript strict** — `strict: true`, pas de `any` sauf cas exceptionnel justifié
- **Functional components** — jamais de class components
- **npm workspaces** — pas de yarn, pas de pnpm
- **Feature-based** — organisation par feature, pas par type technique (pas de `components/`, `hooks/`, `services/` à la racine)
- **Co-location** — test à côté du composant, pas dans un dossier `__tests__/` séparé
- **Barrel exports** — `index.ts` pour l'API publique de chaque module

## Spécifications techniques du projet

Chemin par défaut : `docs/technical-specifications/` (overridable via `CLAUDE.md` du projet).

## Error boundaries

- **Route level** : chaque route lazy-loadée wrappée dans `<ErrorBoundary>` avec fallback page d'erreur
- **Module level** : le module registry intercepte les erreurs de chargement dynamique
- **Composant level** : optionnel pour les composants critiques

## Sécurité frontend

- **XSS** : jamais de `dangerouslySetInnerHTML` sauf avec sanitisation (DOMPurify)
- **Auth** : tokens Keycloak via `core-ui/src/lib/session/`, injection auto dans `HttpClient`
- **CORS** : géré côté backend (.NET), pas de proxy frontend
- **CSP** : headers configurés par nginx en production

## Scaffolding & workflow de conception

Plop generators dans `tools/` : `plop.module.mjs` (scaffold module `-ui` + `-shared`, met à jour workspaces + path aliases) et `plop.openapi.mjs` (codegen OpenAPI → API classes + Zod schemas).

1. **Comprendre le besoin** — clarifier la feature, les écrans, les interactions
2. **Identifier le type** — nouveau module ? nouvelle page dans un module existant ? nouveau composant partagé ?
3. **Concevoir** — lire les références pertinentes, proposer une structure
4. **Documenter** — ADR si décision significative
5. **Valider** — présenter à l'utilisateur AVANT implémentation
6. **Transmettre** — le skill `react-clean-code` prend le relais

## Références

- `references/monorepo-structure.md` — organisation détaillée du monorepo
- `references/module-structure.md` — structure d'un module feature + communication cross-module
- `references/routing-patterns.md` — routing, lazy loading, layouts
- `references/state-management.md` — quand utiliser quoi (local, context, Zustand, custom hooks)
- `references/library-choices.md` — critères de sélection, libs recommandées, Tailwind CSS 4, Zod 4
- `references/api-layer-architecture.md` — pipeline OpenAPI → codegen → HttpClient → useFetch
