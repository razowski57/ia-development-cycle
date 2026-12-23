---
name: tech-spec-from-ba
description: Transformer un document d'analyse BA/PO en spécification technico-fonctionnelle. Utilise ce skill quand l'utilisateur fournit un document BA (user stories, BRD, cahier des charges, analyse fonctionnelle) et veut en dériver la spec technique. Se déclenche aussi pour "spec technique depuis le BA", "transformer les user stories en spec", "convertir l'analyse fonctionnelle", "document BA → spec technique".
---

# Spécification Technico-Fonctionnelle depuis Document BA

Ce skill transforme un **document d'analyse BA/PO** en spécification technico-fonctionnelle en utilisant le template `shared-techno-func-spec`.

## Prérequis

- Un document BA/PO fourni par l'utilisateur (user stories, BRD, cahier des charges, analyse fonctionnelle, wireframes)
- Accès au codebase existant pour identifier les patterns et le code déjà en place

## Workflow

### Étape 1 — Lecture du document source

1. Lire le document BA intégralement
2. Identifier le type de document (user stories, BRD, cahier des charges, wireframes)
3. Extraire :
   - Les exigences fonctionnelles (numérotées si possible)
   - Les acteurs/rôles
   - Les règles métier mentionnées
   - Les contraintes et hypothèses
   - Les critères d'acceptation

### Étape 2 — Identification des manques

Analyser le document pour identifier :

1. **Ambiguïtés** — exigences floues ou interprétables de plusieurs façons
2. **Cas non couverts** — cas d'erreur, cas limites, flux alternatifs non mentionnés
3. **Contradictions** — exigences qui se contredisent
4. **Dépendances** — éléments qui nécessitent des composants non encore spécifiés

Présenter les questions à l'utilisateur (format Q-XXX).

### Étape 3 — Mapping fonctionnel → technique

Pour chaque exigence fonctionnelle :

1. Identifier les entités de domaine nécessaires
2. Mapper vers des commands/queries CQRS
3. Formaliser les règles métier en RG-XXX
4. Identifier les endpoints API nécessaires
5. Identifier les intégrations (events, APIs externes)

### Étape 4 — Exploration du codebase

Si le codebase existe déjà :

1. Identifier les entités et slices existants qui seront impactés
2. Vérifier les conventions en place (nommage, patterns)
3. Identifier les composants Commons.* réutilisables
4. Évaluer l'impact sur le code existant

### Étape 4b — Diagrammes

Générer les diagrammes à partir de l'analyse :
- **MCD / ERD** → skill `mermaid-erd` (modèle de domaine identifié à l'étape 3)
- **Parcours / séquences** → skill `mermaid-diagram` (sequenceDiagram, flowchart — comparaison multi-layout obligatoire)
- **Schémas visuels complexes** → skill `excalidraw-diagram`

### Étape 5 — Rédaction de la spec

Utiliser le template `shared-techno-func-spec` pour structurer le document :

- Section 1 (Contexte) : issu du document BA avec référence source
- Section 2 (Modèle de domaine) : issu du mapping étape 3
- Section 3 (Règles métier) : formalisées depuis le BA + cas limites identifiés
- Section 4 (Vue implémentation) : commands/queries mappées avec traçabilité RG-XXX
- Section 5 (Parcours) : reconstitués depuis les user stories / wireframes
- Section 6 (Contrats API) : dérivés des commands/queries
- Section 7 (Schéma données) : dérivé du modèle de domaine
- Section 8 (Intégrations) : events et APIs identifiés
- Section 9 (Matrice de cas) : happy path + chaque erreur
- Section 10 (Tests) : dérivés des critères d'acceptation BA
- Section 11 (Traçabilité) : **chaque** exigence BA tracée
- Section 12 (Questions) : manques identifiés à l'étape 2

### Étape 6 — Validation

1. Présenter la spec complète à l'utilisateur
2. Vérifier que chaque exigence BA est couverte (traçabilité 100%)
3. Résoudre les questions ouvertes
4. Itérer si nécessaire

## Output

Fichier Markdown dans `docs/specs/{feature-name}.md` suivant la structure du template `shared-techno-func-spec`.

## Règles d'escalation

Quand une ambiguïté est détectée dans le document BA :
1. **Ne PAS deviner** — ne jamais inventer une interprétation
2. **Documenter en Q-XXX** — formuler la question clairement
3. **Proposer des options** — si possible, proposer 2-3 interprétations avec leurs impacts
4. **Prendre une hypothèse temporaire** — documenter en H-XXX si nécessaire pour avancer
5. **Flagguer dans la traçabilité** — marquer la ligne comme "hypothèse"

## Différence avec retro-spec-feature

| | tech-spec-from-ba | retro-spec-feature |
|--|---|---|
| **Input** | Document BA/PO | Code existant |
| **Approche** | Traduire les exigences en spec technique | Analyser le code pour reconstituer la spec |
| **Validation** | Traçabilité BA → spec (100% couverture) | Description du code tel quel + questions |
| **Output** | Même template | Même template |
