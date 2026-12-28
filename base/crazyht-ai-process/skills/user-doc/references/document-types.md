# Templates par type de document

## Guide de prise en main

```markdown
# {Nom de la feature} — Guide de prise en main

## Prérequis

- {Ce dont l'utilisateur a besoin avant de commencer}

## Accéder à {la feature}

1. Connectez-vous à l'application.
2. Dans le menu latéral, cliquez sur **{Menu}**.
3. Sélectionnez **{Sous-menu}**.

![Accès à la feature](assets/access.png)

> Vous devez voir l'écran suivant : {description ou screenshot}.

## {Première action}

1. Cliquez sur **{Bouton}**.
2. Remplissez le champ **{Champ}** avec {valeur attendue}.
3. Cliquez sur **{Valider}**.

![Formulaire rempli](assets/form-filled.png)

> **Résultat** : {Ce que l'utilisateur doit voir}.

## En cas de problème

| Problème | Solution |
|----------|----------|
| {Message d'erreur} | {Action corrective} |
```

## Tutoriel pas-à-pas

```markdown
# Comment {faire X}

## Objectif

À la fin de ce tutoriel, vous saurez {résultat attendu}.

## Étapes

### Étape 1 — {Action}

{Instructions détaillées avec screenshots.}

### Étape 2 — {Action}

{Instructions détaillées avec screenshots.}

### Étape 3 — {Action}

{Instructions détaillées avec screenshots.}

## Vérification

Pour vérifier que tout fonctionne :
1. {Vérification 1}
2. {Vérification 2}

## Questions fréquentes

**Q : {Question ?}**
R : {Réponse.}
```

## Release notes

```markdown
# Release notes — {Version} ({Date})

## Nouvelles fonctionnalités

### {Nom de la feature}

{Description en 1-2 phrases de ce que ça apporte à l'utilisateur.}

![Aperçu de la feature](assets/feature-preview.png)

**Comment l'utiliser** : {Instructions courtes ou lien vers le guide.}

## Améliorations

- **{Amélioration}** — {Description de l'impact pour l'utilisateur.}

## Corrections

- **{Bug corrigé}** — {Ce qui ne fonctionnait pas et ce qui est corrigé.}

## Changements importants

> ⚠️ {Description d'un changement qui nécessite une action de l'utilisateur.}
```

## FAQ

```markdown
# FAQ — {Feature / Module}

## Général

### Comment accéder à {la feature} ?

{Réponse avec lien vers le guide.}

### Que faire si {problème courant} ?

{Solution étape par étape.}

## Fonctionnalités

### Puis-je {action} ?

{Réponse oui/non avec explication.}

### Quelle est la limite de {X} ?

{Réponse avec valeur et justification.}
```

## Règles communes

- Chaque template est un point de départ — adapter selon le besoin
- Les screenshots sont dans `assets/` à côté du document
- Les liens internes utilisent des chemins relatifs
- Les labels d'interface sont en **gras**
- Les raccourcis clavier sont en `backticks`
