---
name: user-doc
description: Rédiger de la documentation utilisateur (guides, tutoriels pas-à-pas, release notes, FAQ) avec captures d'écran et un ton adapté à l'audience. Utilise ce skill quand l'utilisateur veut créer de la doc utilisateur, un guide de prise en main, des release notes, ou documenter une fonctionnalité pour les utilisateurs finaux. Se déclenche aussi pour "doc utilisateur", "guide", "tutoriel", "release notes", "FAQ", "documentation de la feature".
---

# Documentation Utilisateur

Skill de rédaction de documentation orientée **utilisateur final** (pas développeur). Le ton est accessible, les instructions sont visuelles, les étapes sont numérotées.

## Principes

1. **Audience first** — adapter le vocabulaire et le niveau de détail à l'audience cible
2. **Montrer, pas expliquer** — captures d'écran > description textuelle
3. **Étapes numérotées** — chaque action est une étape claire et vérifiable
4. **Résultat attendu** — chaque section finit par ce que l'utilisateur doit voir/obtenir
5. **Pas de jargon** — expliquer les termes techniques quand ils sont inévitables

## Types de documents

### Guide de prise en main
Pour les nouveaux utilisateurs — première utilisation de la feature.

### Tutoriel pas-à-pas
Pour une tâche spécifique — "Comment faire X".

### Release notes
Pour informer des changements — nouvelles fonctionnalités, corrections, breaking changes.

### FAQ
Pour les questions récurrentes — format question/réponse.

Pour les templates de chaque type → lire `references/document-types.md`

## Workflow

### Étape 1 — Cadrage

1. **Audience** — qui va lire ce document ? (utilisateur final, admin, power user)
2. **Type** — quel format ? (guide, tutoriel, release notes, FAQ)
3. **Périmètre** — quelle feature / version / module ?
4. **Langue** — français par défaut (overridable)

### Étape 2 — Captures d'écran

Si l'application est accessible (via browser automation ou URL) :
1. Naviguer vers les écrans pertinents
2. Capturer les états importants (avant/après, formulaires remplis, résultats)
3. Annoter si nécessaire (flèches, encadrés, numéros d'étapes)
4. Sauvegarder dans `assets/` à côté du document

Si l'application n'est pas accessible :
1. Demander à l'utilisateur de fournir les captures
2. Ou décrire textuellement les écrans avec des placeholders `[Screenshot: description]`

### Étape 3 — Rédaction

Suivre le template du type choisi (voir `references/document-types.md`) :
- Phrases courtes (max 20 mots par phrase)
- Vocabulaire métier de l'application (pas de termes techniques internes)
- 1 action par étape
- Résultat attendu après chaque étape clé

### Étape 4 — Validation

1. Relire à voix haute — si c'est compliqué à lire, c'est compliqué pour l'utilisateur
2. Vérifier que chaque étape est vérifiable (l'utilisateur sait s'il a réussi)
3. Vérifier les captures (correspondent-elles au texte ?)
4. Soumettre à l'utilisateur pour review

## Output

| Élément | Détail |
|---------|--------|
| **Format** | Markdown (.md) |
| **Langue** | Français par défaut |
| **Emplacement** | `docs/user-guides/{feature-name}/` dans le repo cible |
| **Images** | `docs/user-guides/{feature-name}/assets/` |
| **Contenu** | Selon le type de document (guide, tutoriel, release notes, FAQ) |

## Ton et style

### À faire
- Tutoyer ou vouvoyer selon la convention du projet (demander)
- Utiliser des verbes d'action ("Cliquez sur", "Saisissez", "Sélectionnez")
- Commencer chaque étape par un verbe à l'impératif
- Mentionner les labels exacts des boutons/menus (en **gras**)

### À éviter
- Jargon technique ("API", "backend", "handler", "CQRS")
- Condescendance ("Il suffit de...", "C'est simple...")
- Phrases trop longues (> 20 mots)
- Explication de l'implémentation interne

## Références

- `references/document-types.md` — templates pour chaque type de document
