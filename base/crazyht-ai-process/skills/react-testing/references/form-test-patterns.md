# Patterns — Tests de formulaires (RHF + Zod)

## Validation errors

```typescript
it('should display validation errors on invalid submit', async () => {
  const user = userEvent.setup();
  renderWithProviders(<CreateCampaignForm onSubmit={vi.fn()} />);

  await user.click(screen.getByRole('button', { name: /submit/i }));

  expect(await screen.findByText(/name is required/i)).toBeInTheDocument();
  expect(await screen.findByText(/email is invalid/i)).toBeInTheDocument();
});
```

## Valid submit

```typescript
it('should call onSubmit with form data on valid submit', async () => {
  const onSubmit = vi.fn();
  const user = userEvent.setup();
  renderWithProviders(<CreateCampaignForm onSubmit={onSubmit} />);

  await user.type(screen.getByLabelText(/name/i), 'My Campaign');
  await user.type(screen.getByLabelText(/email/i), 'test@example.com');
  await user.click(screen.getByRole('button', { name: /submit/i }));

  await waitFor(() => {
    expect(onSubmit).toHaveBeenCalledWith(
      expect.objectContaining({ name: 'My Campaign', email: 'test@example.com' }),
    );
  });
});
```

## Règles

- Toujours tester les deux chemins : validation error + submit valide
- `userEvent.setup()` avant chaque interaction
- `findByText` (async) pour les messages d'erreur de validation (Zod est async)
- `waitFor` pour vérifier l'appel `onSubmit` (RHF fait la validation puis appelle)
- `renderWithProviders` pour les formulaires qui dépendent de i18n/router
- `expect.objectContaining()` pour ne vérifier que les champs pertinents
- Ne pas tester les messages Zod exacts — tester la présence d'un message d'erreur
