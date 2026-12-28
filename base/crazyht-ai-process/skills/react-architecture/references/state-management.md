# State Management

## Règle d'or : utiliser le minimum nécessaire

Ne pas introduire de state management global si le state local suffit.

## Matrice de décision

| Type de state | Solution | Quand |
|---------------|----------|-------|
| State UI local | `useState` | Toggle, formulaire, modal ouverte/fermée |
| State UI partagé (petit périmètre) | `useContext` | Theme, langue, user courant |
| State serveur (données API) | **Custom hooks + fetch** | Données provenant de l'API |
| State client global complexe | **Zustand** | Wizard multi-étapes, state cross-module |
| State formulaire | **React Hook Form** | Formulaires complexes avec validation |

## Custom hooks pour le server state

Le data fetching utilise des hooks custom avec l'API `fetch` native :

### Organisation

```
hooks/
├── useKycReviewList.ts      # Hook fetch liste
├── useKycReviewDetail.ts    # Hook fetch détail
└── useKycReviewMutations.ts # Hook mutations (create, update, delete)
```

### Conventions

- 1 hook par endpoint (ou groupe d'endpoints liés)
- Le hook gère le loading/error/data state
- Pas d'appels fetch directs dans les composants — toujours via un hook
- Zustand peut compléter pour le cache si nécessaire

## Zustand (client state)

Zustand (5.0+) pour le state client partagé :
- Le state doit être partagé entre des composants non liés
- Le state est purement client (pas de données serveur)
- `useContext` ne suffit plus (trop de re-renders, trop complexe)

### Exemple de store

```typescript
import { create } from 'zustand';

interface WizardStore {
  currentStep: number;
  data: Record<string, unknown>;
  nextStep: () => void;
  prevStep: () => void;
  setStepData: (step: number, data: Record<string, unknown>) => void;
  reset: () => void;
}

export const useWizardStore = create<WizardStore>((set) => ({
  currentStep: 0,
  data: {},
  nextStep: () => set((state) => ({ currentStep: state.currentStep + 1 })),
  prevStep: () => set((state) => ({ currentStep: Math.max(0, state.currentStep - 1) })),
  setStepData: (step, stepData) =>
    set((state) => ({ data: { ...state.data, [step]: stepData } })),
  reset: () => set({ currentStep: 0, data: {} }),
}));
```

### Conventions Zustand

- 1 store par concern : `use{Feature}Store`
- Actions dans le store, pas dans les composants
- Selectors pour minimiser les re-renders : `const step = useWizardStore((s) => s.currentStep)`

## Ce qu'on n'utilise PAS

| Outil | Pourquoi |
|-------|----------|
| Redux | Trop verbeux pour nos besoins |
| MobX | Paradigme différent, pas aligné avec l'approche React hooks |
| Recoil/Jotai | Zustand couvre le même besoin avec une API plus simple |
| TanStack Query | Pas dans la stack actuelle |

## Anti-patterns

- **Tout dans un store global** — la majorité du state devrait être local
- **Prop drilling excessif** — si on passe des props sur 4+ niveaux, extraire un context ou un hook
- **Fetch dans les composants** — toujours passer par un hook custom
