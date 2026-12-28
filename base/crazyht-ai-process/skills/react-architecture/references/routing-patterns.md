# Patterns de Routing

## Stack

react-router-dom v7 avec :
- Lazy loading des modules
- Layouts imbriqués
- Route guards (auth)

## Organisation des routes

### Routing principal (app)

```typescript
// apps/portal/src/layouts/PortalRoutes.tsx
import { Routes, Route } from 'react-router-dom';
import { lazy, Suspense } from 'react';
import { PortalLayout } from './PortalLayout';
import { DashboardPage } from '../pages/DashboardPage';
import { Loading } from '@acme/core-ui';

// Lazy load au niveau du module (pas du composant)
const KycCampaignsRoutes = lazy(() =>
  import('@acme/kyc-campaigns-ui').then(m => ({
    default: m.KycCampaignsRoutes
  }))
);

export function PortalRoutes() {
  return (
    <Routes>
      <Route element={<PortalLayout />}>
        <Route path="/" element={<DashboardPage />} />
        <Route path="kyc-campaigns/*" element={
          <Suspense fallback={<Loading />}>
            <KycCampaignsRoutes />
          </Suspense>
        } />
      </Route>
    </Routes>
  );
}
```

### Routes d'un module

```typescript
// modules/kyc-campaigns/kyc-campaigns-ui/src/routes/kycCampaigns.routes.tsx
import { Routes, Route } from 'react-router-dom';
import { KycReviewListPage } from '../pages/KycReviewListPage';
import { KycReviewDetailPage } from '../pages/KycReviewDetailPage';

export function KycCampaignsRoutes() {
  return (
    <Routes>
      <Route index element={<KycReviewListPage />} />
      <Route path=":reviewId" element={<KycReviewDetailPage />} />
    </Routes>
  );
}
```

## Lazy loading

- Chaque module est chargé en lazy (`React.lazy` + `Suspense`)
- Le code splitting se fait au niveau du module, pas du composant
- Le composant lazy-loadé est wrappé dans `<Suspense>` avec fallback `<Loading />`

## Layouts imbriqués

```
PortalLayout (sidebar + header, utilise <Outlet /> pour le contenu)
  └── DashboardPage
  └── KycCampaignsRoutes
       └── KycReviewListPage
       └── KycReviewDetailPage
  └── ReferentialsRoutes
       └── ...
```

- `<Outlet />` dans le layout pour rendre les routes enfants
- Le layout principal fournit la sidebar, le header, le breadcrumb
- Les modules n'ont pas besoin de connaître le layout parent

## Route guards

```typescript
import type { ReactNode } from 'react';
import { Navigate } from 'react-router-dom';
import { useAuth } from '@acme/core-ui';

function RequireAuth({ children }: { children: ReactNode }) {
  const { isAuthenticated } = useAuth();

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  return <>{children}</>;
}
```

## Conventions

- URLs en kebab-case : `/kyc-campaigns`, `/kyc-reviews/:reviewId`
- Pas de routes imbriquées profondes (max 3 niveaux)
- Chaque module gère ses propres sous-routes
- Le routing principal ne connaît que le point d'entrée des modules
