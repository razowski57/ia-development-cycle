# Choix de librairies

## Librairies adoptées (stack actuelle)

| Domaine | Librairie | Justification |
|---------|-----------|---------------|
| UI Components | **shadcn/ui** + Radix | Composants accessibles, customisables, pas de runtime |
| Styling | **Tailwind CSS** | Utility-first, design tokens, purge automatique |
| Routing | **react-router-dom v7** | Layouts imbriqués, lazy loading, type-safe |
| Data fetching | **Custom hooks + fetch** | Hooks custom avec fetch API |
| Forms | **React Hook Form** | Performance (uncontrolled), validation intégrée |
| Form validation | **Zod 4** | Schema-first, intégration React Hook Form |
| i18n | **react-i18next** | Namespaces, lazy loading traductions, interpolation |
| Auth | **Custom + Keycloak** | SSO entreprise, OIDC |
| Date | **date-fns 4** | Tree-shakeable, immutable, locale support |
| Testing | **Vitest 4** + RTL + Playwright | Rapide (Vite-native), compatible Jest API |
| Linting | **ESLint** (flat config) | Standard, extensible, auto-fix |
| Formatting | **Prettier** | Déterministe, intégré ESLint |

## Critères d'évaluation pour une nouvelle lib

Avant d'ajouter une dépendance, évaluer :

### 1. Nécessité
- Le besoin peut-il être couvert par une lib existante de la stack ?
- Peut-on l'implémenter simplement sans lib ?

### 2. Qualité
- **Maintenance** : commits récents, issues traitées, roadmap
- **Communauté** : stars GitHub, downloads npm, StackOverflow
- **TypeScript** : types intégrés (pas @types/)
- **Bundle size** : vérifier sur bundlephobia.com, tree-shaking supporté ?

### 3. Compatibilité
- Fonctionne avec React 19+ et Vite 7+ ?
- Pas de conflit avec les libs existantes ?
- Compatible ESM ?

### 4. Pérennité
- Entreprise ou communauté derrière ?
- Alternatives en cas d'abandon ?
- Breaking changes fréquents ?

## Processus d'ajout

1. Documenter le besoin et les alternatives évaluées
2. Vérifier les critères ci-dessus
3. Prototyper sur un cas simple
4. Valider avec l'équipe
5. Ajouter dans le package concerné (pas à la racine sauf dev dependency)

## Anti-patterns

- **Micro-dépendances** — pas de lib pour `is-odd`, `left-pad`
- **Lib pour tout** — React natif suffit souvent (useState, useContext, useReducer)
- **Version pinning excessif** — utiliser `^` pour les patches, pin uniquement si instabilité connue
- **Dépendances fantômes** — toute lib utilisée doit être déclarée dans le bon package.json

## Tailwind CSS 4

Tailwind 4 utilise une **config CSS-first** (plus de `tailwind.config.js`) :

```css
/* app.css */
@import "tailwindcss";
```

Plugin Vite : `@tailwindcss/vite` dans `vite.config.ts`. Pas de PostCSS config séparée.

## Zod 4

Zod 4 a des breaking changes par rapport à Zod 3 :
- `z.object()` et `z.infer<>` restent l'API standard — le code Acme les utilise partout
- Le codegen OpenAPI (`plop.openapi`) génère des schemas Zod 4 avec `z.object()`
- Les nouvelles fonctionnalités Zod 4 (meilleur tree-shaking, erreurs reformatées) sont transparentes
- Consulter le changelog Zod 4 pour les breaking changes sur les edge cases (unions, transformations)
