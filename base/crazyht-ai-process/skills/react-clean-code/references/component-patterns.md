# Patterns — Composants

## Composant simple (interactif)

```tsx
import { useTranslation } from 'react-i18next';
import type { KycReviewSummary } from '../types/kycReview.types';

interface KycReviewCardProps {
  review: KycReviewSummary;
  onSelect: (id: string) => void;
}

export function KycReviewCard({ review, onSelect }: KycReviewCardProps) {
  const { t } = useTranslation('kyc-campaigns');

  return (
    <button
      type="button"
      className="w-full text-left rounded-lg border p-4 hover:bg-accent cursor-pointer"
      onClick={() => onSelect(review.id)}
    >
      <h3 className="font-semibold">{review.name}</h3>
      <p className="text-sm text-muted-foreground">
        {t('review.status')}: {review.status}
      </p>
    </button>
  );
}
```

> Utiliser `<button>` pour les éléments cliquables — jamais `<div>` ou `<article>` avec `role="button"`. Le `<button>` gère nativement le focus, Enter et Space.

## Composant avec children

```tsx
import type { ReactNode } from 'react';

interface CardProps {
  title: string;
  children: ReactNode;
  actions?: ReactNode;
}

export function Card({ title, children, actions }: CardProps) {
  return (
    <div className="rounded-lg border">
      <div className="flex items-center justify-between border-b p-4">
        <h2 className="text-lg font-semibold">{title}</h2>
        {actions && <div className="flex gap-2">{actions}</div>}
      </div>
      <div className="p-4">{children}</div>
    </div>
  );
}
```

## Composant avec états async

```tsx
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Skeleton, Alert, AlertDescription } from '@acme/core-ui';
import { useKycReviewList } from '../hooks/useKycReviewList';
import { KycReviewCard } from './KycReviewCard';

export function KycReviewList() {
  const { t } = useTranslation('kyc-campaigns');
  const navigate = useNavigate();
  const { data, isLoading, error } = useKycReviewList();

  if (isLoading) {
    return <Skeleton className="h-48 w-full" />;
  }

  if (error) {
    return (
      <Alert variant="destructive">
        <AlertDescription>
          {t('review.list.error', { message: error.message })}
        </AlertDescription>
      </Alert>
    );
  }

  if (!data?.length) {
    return (
      <p className="text-center text-muted-foreground py-8">
        {t('review.list.empty')}
      </p>
    );
  }

  return (
    <div className="space-y-4">
      {data.map((review) => (
        <KycReviewCard
          key={review.id}
          review={review}
          onSelect={(id) => navigate(`/kyc-campaigns/${id}`)}
        />
      ))}
    </div>
  );
}
```

## État d'un composant du design system

Quand un écran passe par un composant transverse (tableau de données, formulaire, champ, carte,
select, stepper, modale), ses états (vide, erreur, chargement, désactivé) se demandent **à ce
composant** : il les rend dans la même enveloppe que l'état nominal, avec le même cadre, la même
largeur et le même espacement. Les reconstruire à côté, dans une autre branche, fait diverger
l'écran du composant, et fait perdre cette enveloppe dès que le design system conditionne ses
styles à la structure (sélecteur d'enfant, `:has()`, variable posée par le parent), ce que jsdom
ne montre pas.

Exemple sur le chargement d'une carte :

```tsx
// ❌ Le chargement contourne la carte : le squelette fait main n'a ni son en-tête, ni son
//    cadre, ni sa hauteur, et la page saute quand la carte apparaît.
return isLoading ? (
  <div className="skeleton h-40" />
) : (
  <Card title={t('invoice.summary')}>
    <InvoiceSummary invoice={invoice} />
  </Card>
);

// ✅ Le chargement est confié à la carte, qui le rend dans sa propre enveloppe.
return (
  <Card title={t('invoice.summary')} loading={isLoading}>
    {invoice ? <InvoiceSummary invoice={invoice} /> : null}
  </Card>
);
```

Même règle sur l'erreur d'un champ de formulaire :

```tsx
// ❌ L'erreur est posée sous le champ, hors du composant : ni son style, ni son lien
//    `aria-describedby` avec le champ.
<FormField name="email" label={t('user.email')} />
{errors.email ? <p className="error">{errors.email.message}</p> : null}

// ✅ L'erreur est confiée au champ, qui la rend à sa place et la relie à la saisie.
<FormField name="email" label={t('user.email')} error={errors.email?.message} />
```

Si le composant ne sait pas rendre l'état voulu (illustration, action), fais-le évoluer (un
emplacement pour un état riche, par exemple), ou demande-le à qui en a la charge, plutôt que de
reconstruire l'état à côté. Même avec son enveloppe recopiée, une reconstruction diverge du
composant et la revue la relève comme un défaut de conception `majeur`.

## Compound Component

> **Note** : en TypeScript strict, assigner des propriétés sur une function component (`Tabs.Tab = ...`) ne compile pas directement. On utilise `Object.assign` pour créer un composant typé avec sous-composants.

```tsx
import { createContext, useContext, useState, type ReactNode, type FC } from 'react';

interface TabsContextValue {
  activeTab: string;
  setActiveTab: (tab: string) => void;
}

interface TabsProps {
  defaultTab: string;
  children: ReactNode;
}

interface TabProps {
  id: string;
  children: ReactNode;
}

interface PanelProps {
  id: string;
  children: ReactNode;
}

const TabsContext = createContext<TabsContextValue | null>(null);

function useTabsContext() {
  const context = useContext(TabsContext);
  if (!context) throw new Error('Must be used within <Tabs>');
  return context;
}

function TabsRoot({ defaultTab, children }: TabsProps) {
  const [activeTab, setActiveTab] = useState(defaultTab);

  return (
    <TabsContext.Provider value={{ activeTab, setActiveTab }}>
      {children}
    </TabsContext.Provider>
  );
}

function Tab({ id, children }: TabProps) {
  const { activeTab, setActiveTab } = useTabsContext();
  return (
    <button
      type="button"
      role="tab"
      aria-selected={activeTab === id}
      onClick={() => setActiveTab(id)}
    >
      {children}
    </button>
  );
}

function Panel({ id, children }: PanelProps) {
  const { activeTab } = useTabsContext();
  if (activeTab !== id) return null;
  return <div role="tabpanel">{children}</div>;
}

type TabsComponent = typeof TabsRoot & {
  Tab: typeof Tab;
  Panel: typeof Panel;
};

export const Tabs: TabsComponent = Object.assign(TabsRoot, { Tab, Panel });
```

## Règles

- 1 composant exporté par fichier (les sous-composants internes sont OK)
- Fichier + composant = même nom PascalCase
- Props interface en haut du fichier, nommée `{Component}Props`
- Tous les types importés explicitement (`import type { X } from '...'`)
- Toujours gérer les 3 états : loading, error, empty/success
- Rendre chaque état par le composant qui rend l'état nominal (tableau, formulaire, carte, select…) : on le lui demande, et on fait évoluer le composant s'il ne sait pas le rendre
- Préférer `function` declaration à `const` arrow pour les composants (meilleur debugging)
- HTML sémantique : `<button>` pour les cliquables, `<nav>` pour la navigation, etc.
- Compound components : utiliser `Object.assign` pour la compatibilité TypeScript strict
