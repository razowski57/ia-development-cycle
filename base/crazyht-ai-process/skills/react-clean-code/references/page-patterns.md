# Patterns — Pages

## Page liste

```tsx
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Button } from '@acme/core-ui';
import { KycReviewList } from '../components/KycReviewList';

export function KycReviewListPage() {
  const { t } = useTranslation('kyc-campaigns');
  const navigate = useNavigate();

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">{t('review.list.title')}</h1>
        <Button onClick={() => navigate('/kyc-campaigns/new')}>
          {t('review.list.create')}
        </Button>
      </div>

      <KycReviewList />
    </div>
  );
}
```

## Page détail

```tsx
import { useParams } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { Alert, AlertDescription, Badge } from '@acme/core-ui';
import { useKycReviewDetail } from '../hooks/useKycReviewDetail';
import { KycReviewDetail } from '../components/KycReviewDetail';
import { PageSkeleton } from '../components/PageSkeleton';

export function KycReviewDetailPage() {
  const { reviewId } = useParams<{ reviewId: string }>();
  const { t } = useTranslation('kyc-campaigns');

  // useParams retourne string | undefined — le hook gère undefined via early return
  const { data: review, isLoading, error } = useKycReviewDetail(reviewId);

  if (isLoading) return <PageSkeleton />;

  if (error || !review) {
    return (
      <Alert variant="destructive">
        <AlertDescription>{t('review.detail.notFound')}</AlertDescription>
      </Alert>
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">{review.name}</h1>
        <Badge>{review.status}</Badge>
      </div>

      <KycReviewDetail review={review} />
    </div>
  );
}
```

## Règles

- Les pages orchestrent, elles ne contiennent pas de logique complexe
- Le data fetching est dans les hooks, pas dans la page
- Le rendu est dans les composants, pas dans la page
- La page gère le layout de la page (titre, actions, disposition)
- Toujours gérer les états loading/error
- Pas de non-null assertions (`!`) — le hook gère `undefined` via `enabled` ou early return
- Tous les imports explicites (pas d'import implicite)
- Nommage : `{Feature}{Action}Page.tsx`
