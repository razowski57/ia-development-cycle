---
name: tech-spec-scratch
description: Créer une spécification technique pour un nouveau composant à partir d'une idée ou d'un besoin. Utilise ce skill quand l'utilisateur a une idée de composant technique à créer (lib, service, SDK, pattern) et veut le spécifier avant de coder. Se déclenche aussi pour "je veux créer une lib pour...", "spec technique from scratch", "concevoir un nouveau composant", "documenter avant de coder".
---

# Spécification Technique From Scratch

Ce skill guide la création d'une spécification technique pour un **nouveau** composant technique (pas encore codé) en utilisant le template `shared-tech-spec`.

## Prérequis

- Une idée ou un besoin identifié pour un composant technique
- Accès au codebase existant pour identifier les patterns en place

## Workflow

### Étape 1 — Cadrage du besoin

Questions à poser à l'utilisateur :

1. **Quel problème résout ce composant ?** — Pourquoi il est nécessaire
2. **Qui va l'utiliser ?** — Quels domaines, quels développeurs
3. **Existe-t-il déjà une solution ?** — Lib externe, code existant à refactorer ?
4. **Quelles sont les contraintes ?** — Performance, compatibilité, deadline
5. **Quel est le périmètre ?** — Ce qu'il fait et ce qu'il ne fait PAS

### Étape 2 — Exploration du codebase

Analyser le code existant pour identifier :

1. **Patterns en place** — comment les autres composants Commons.* sont structurés
2. **Conventions** — lire les specs techniques existantes dans `docs/technical-specifications/`
3. **Intégrations** — comment le nouveau composant s'intègre avec l'existant
4. **Besoins des consommateurs** — grep le code pour trouver où le besoin se manifeste

### Étape 3 — Proposition d'architecture

Proposer à l'utilisateur :

1. **Approches possibles** — au moins 2 approches avec trade-offs
2. **Recommandation** — l'approche recommandée avec justification
3. **Interfaces préliminaires** — signatures des interfaces publiques envisagées
4. **Estimation** — complexité (S/M/L), modules impactés

Inclure des diagrammes si pertinent : skill `mermaid-erd` pour le modèle de données, skill `mermaid-diagram` pour l'architecture (classDiagram/flowchart avec comparaison multi-layout), ou `excalidraw-diagram` pour les schémas visuels complexes.

Attendre la validation de l'utilisateur avant de continuer.

### Étape 4 — Rédaction de la spec

Utiliser le template `shared-tech-spec` pour structurer le document :

- Section 1 (Objectifs) : issu du cadrage étape 1
- Section 2 (ADR) : issu des choix étape 3
- Sections 3-6 (Interfaces, comportements, structure, config) : issu de la proposition
- Section 7 (Guide d'utilisation) : exemples d'usage anticipés
- Section 8 (Contraintes) : issu du cadrage
- Sections 9-12 : compléter selon les besoins

### Étape 5 — Validation

1. Présenter la spec complète à l'utilisateur
2. Itérer sur les retours
3. Sauvegarder dans `docs/technical-specifications/{component-name}.md`

## Output

Fichier Markdown dans `docs/technical-specifications/{component-name}.md` suivant la structure du template `shared-tech-spec`.

## Différence avec retro-spec-component

| | tech-spec-scratch | retro-spec-component |
|--|---|---|
| **Input** | Idée / besoin | Code existant |
| **Approche** | Concevoir puis documenter | Analyser puis documenter |
| **Validation** | Choix d'architecture à valider | Description du code tel quel |
| **Output** | Même template | Même template |
