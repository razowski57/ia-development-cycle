# Patterns — Formulaires

## Stack : React Hook Form + Zod 4

## Schéma de validation (Zod)

```typescript
import { z } from 'zod';

export const createReviewSchema = z.object({
  name: z.string()
    .min(1, 'Le nom est requis')
    .max(200, 'Le nom ne doit pas dépasser 200 caractères'),
  description: z.string().optional(),
});

export type CreateReviewFormData = z.infer<typeof createReviewSchema>;
```

> **Note** : les inputs HTML retournent des strings, pas des Date. Pour les champs date, utiliser `z.string()` + `.refine()` pour la validation, et convertir en Date côté handler si nécessaire. Ajouter les champs du schéma dans le formulaire (chaque champ validé doit avoir un input correspondant).

## Formulaire complet

```tsx
import { useId } from 'react';

import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { useTranslation } from 'react-i18next';

import { Button, Label, Input, Textarea } from '@acme/core-ui';
import { createReviewSchema, type CreateReviewFormData } from '../types/kycReview.types';

interface KycReviewFormProps {
  defaultValues?: Partial<CreateReviewFormData>;
  onSubmit: (data: CreateReviewFormData) => void | Promise<void>;
  isSubmitting?: boolean;
  error?: string | null;
}

export function KycReviewForm({
  defaultValues,
  onSubmit,
  isSubmitting = false,
  error,
}: KycReviewFormProps) {
  const { t } = useTranslation('kyc-campaigns');
  const nameId = useId();
  const descriptionId = useId();

  const form = useForm<CreateReviewFormData>({
    resolver: zodResolver(createReviewSchema),
    defaultValues: {
      name: '',
      description: '',
      ...defaultValues,
    },
  });

  return (
    <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-4">
      {error && (
        <p className="text-sm text-destructive">{error}</p>
      )}

      <div className="space-y-2">
        <Label htmlFor={nameId}>{t('review.form.name')}</Label>
        <Input
          id={nameId}
          {...form.register('name')}
          aria-invalid={!!form.formState.errors.name}
        />
        {form.formState.errors.name && (
          <p className="text-sm text-destructive">
            {form.formState.errors.name.message}
          </p>
        )}
      </div>

      <div className="space-y-2">
        <Label htmlFor={descriptionId}>{t('review.form.description')}</Label>
        <Textarea
          id={descriptionId}
          {...form.register('description')}
          aria-invalid={!!form.formState.errors.description}
        />
        {form.formState.errors.description && (
          <p className="text-sm text-destructive">
            {form.formState.errors.description.message}
          </p>
        )}
      </div>

      <div className="flex justify-end gap-2">
        <Button type="button" variant="outline" onClick={() => form.reset()}>
          {t('common.reset')}
        </Button>
        <Button type="submit" disabled={isSubmitting}>
          {isSubmitting ? t('common.saving') : t('common.save')}
        </Button>
      </div>
    </form>
  );
}
```

## Formulaire connecté à une mutation

```tsx
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next';
import { useKycReviewMutations } from '../hooks/useKycReviewMutations';
import { KycReviewForm } from '../components/KycReviewForm';
import type { CreateReviewFormData } from '../types/kycReview.types';

export function CreateKycReviewPage() {
  const { t } = useTranslation('kyc-campaigns');
  const navigate = useNavigate();
  const { create, isPending, error } = useKycReviewMutations();

  const handleSubmit = async (data: CreateReviewFormData) => {
    try {
      const result = await create(data);
      navigate(`/kyc-campaigns/${result.id}`);
    } catch (err: unknown) {
      // L'erreur est stockée dans le hook (state error) et affichée via la prop error.
      // On log pour le debugging, le rethrow n'est pas nécessaire car le hook gère le state.
      console.error('Failed to create review:', err);
    }
  };

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <h1 className="text-2xl font-bold">{t('review.create.title')}</h1>
      <KycReviewForm
        onSubmit={handleSubmit}
        isSubmitting={isPending}
        error={error?.message}
      />
    </div>
  );
}
```

## Règles

- Zod 4 pour la validation (schema-first, inférence des types)
- React Hook Form avec `zodResolver`
- Le formulaire est un composant réutilisable (create + edit)
- `defaultValues` pour le mode édition
- `onSubmit` callback — le formulaire ne connaît pas les mutations
- `isSubmitting` pour désactiver le bouton pendant la soumission
- `error` prop pour afficher les erreurs de mutation
- Labels + `htmlFor` + `aria-invalid` sur **tous** les inputs pour l'accessibilité
- Messages d'erreur sous chaque champ
- `z.string()` pour les champs date (les inputs HTML retournent des strings)
- Chaque champ du schéma Zod doit avoir un input correspondant dans le formulaire
- Tous les imports explicites
