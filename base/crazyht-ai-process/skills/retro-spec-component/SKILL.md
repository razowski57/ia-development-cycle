---
name: retro-spec-component
description: Rétro-spécifier un composant technique existant (librairie, package, service d'infrastructure, SDK) en analysant le code source et en produisant une spec technique complète. Utilise ce skill quand l'utilisateur veut documenter un composant existant, comprendre une lib interne, ou créer la spec technique d'un composant déjà codé. Se déclenche aussi pour "documente ce composant", "rétro-spec", "fais la spec de cette lib", "documente Commons.Core".
---

# Rétro-Spécification de Composant Technique

Ce skill analyse un composant technique **existant** dans le code source et produit une spécification technique complète en utilisant le template `shared-tech-spec`.

## Prérequis

- Accès au code source du composant à analyser
- Lire les specs techniques existantes du projet (`docs/technical-specifications/`) si elles existent

## Workflow

### Étape 1 — Cadrage

1. Identifier le composant à documenter (nom, chemin, projet)
2. Vérifier qu'une spec n'existe pas déjà dans `docs/technical-specifications/`
3. Confirmer le périmètre avec l'utilisateur

### Étape 2 — Analyse du code

Utiliser l'agent `agents/component-analyzer.md` pour scanner le composant :

1. **Structure** — lister les fichiers, dossiers, projets
2. **Interfaces publiques** — extraire toutes les interfaces, classes publiques, méthodes d'extension
3. **Types publics** — records, enums, DTOs exposés
4. **Configuration** — options, enregistrement DI, méthodes d'extension pour `IServiceCollection`
5. **Dépendances** — packages NuGet, projets référencés
6. **Tests** — identifier les tests existants, stratégie de test en place
7. **Consommateurs** — qui utilise ce composant ? grep des usings/imports

### Étape 3 — Extraction des contrats

Pour chaque interface publique :
1. Extraire la signature complète avec XML docs
2. Identifier les comportements garantis (null handling, thread-safety, etc.)
3. Identifier les erreurs possibles (Result types, exceptions)
4. Documenter les invariants

### Étape 3b — Diagrammes

Si le composant a des relations de données ou une architecture interne complexe :
- **MCD / ERD** → skill `mermaid-erd`
- **Architecture / classes** → skill `mermaid-diagram` (classDiagram, flowchart — comparaison multi-layout obligatoire)
- **Schémas visuels complexes** → skill `excalidraw-diagram`

### Étape 4 — Rédaction

Utiliser le template `shared-tech-spec` pour structurer le document :
- Remplir chaque section avec les informations extraites du code
- Marquer les sections non applicables avec "N/A"
- Ajouter des exemples d'utilisation extraits des consommateurs ou des tests

### Étape 5 — Validation

1. Présenter le document à l'utilisateur pour review
2. Identifier les questions ouvertes (comportements non documentés, choix non expliqués)
3. Itérer si nécessaire

## Output

Fichier Markdown dans `docs/technical-specifications/{component-name}.md` suivant la structure du template `shared-tech-spec`.

## Agents

- `agents/component-analyzer.md` — agent spécialisé pour l'analyse de code d'un composant
