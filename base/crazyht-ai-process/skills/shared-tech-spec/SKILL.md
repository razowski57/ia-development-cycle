---
name: shared-tech-spec
description: Structure de sortie pour les spécifications techniques de composants (librairies, packages, services d'infrastructure, SDK, patterns transversaux). Ce template est utilisé par les skills retro-spec-component et tech-spec-scratch. Se déclenche aussi quand l'utilisateur demande "comment structurer une spec technique", "template de spec composant", "format de documentation technique".
---

# Template — Spécification Technique de Composant

Ce skill définit la **structure de sortie** pour documenter un composant technique. Il ne contient pas de workflow d'analyse — c'est le rôle des skills `retro-spec-component` et `tech-spec-scratch` qui appellent ce template.

## Principes

- Documenter le **quoi** et le **pourquoi**, jamais le **comment** (pas de code d'implémentation)
- Se concentrer sur les **interfaces et contrats**, pas les détails internes
- Le document doit permettre à un développeur de **consommer** le composant sans lire le code source
- Langue : **français** pour le texte, **anglais** pour le code et les noms techniques

## Structure du document

Le document de sortie suit cette structure (sections 1 à 12). Toutes les sections sont obligatoires sauf la section 12 (Glossaire) qui est optionnelle.

### Section 1 — Objectifs et contexte

```markdown
# {Nom du composant}

## 1. Objectifs et contexte

### 1.1 Objectif
{Pourquoi ce composant existe. Quel problème il résout.}

### 1.2 Périmètre
{Ce que le composant fait et ne fait PAS.}

### 1.3 Consommateurs cibles
{Qui utilise ce composant : quels domaines, quels layers.}
```

### Section 2 — Décisions d'architecture (ADR)

```markdown
## 2. Décisions d'architecture

### ADR-001: {Titre de la décision}
- **Contexte** : {Pourquoi cette décision a été prise}
- **Décision** : {Ce qui a été choisi}
- **Alternatives écartées** : {Avec justification}
- **Conséquences** : {Impact positif et négatif}
```

### Section 3 — Contrats d'interface

```markdown
## 3. Contrats d'interface

### 3.1 Interfaces publiques
{Lister chaque interface avec sa signature, ses paramètres, et son contrat.}

### 3.2 Types publics
{Records, enums, DTOs exposés par le composant.}

### 3.3 Extensions
{Méthodes d'extension exposées pour le DI ou les consumers.}
```

> **Règle** : ne documenter que les membres publics. Pas de méthodes internes.

### Section 4 — Comportements garantis

```markdown
## 4. Comportements garantis

### 4.1 Invariants
{Ce qui est toujours vrai quand on utilise ce composant.}

### 4.2 Gestion d'erreurs
{Comment les erreurs sont communiquées (Result<T>, exceptions, etc.).}

### 4.3 Thread-safety
{Le composant est-il thread-safe ? Sous quelles conditions ?}

### 4.4 Performance
{Garanties de performance, complexité, limites connues.}
```

### Section 5 — Structure interne (vue d'ensemble)

```markdown
## 5. Structure

### 5.1 Organisation du projet
{Arborescence des dossiers et fichiers principaux.}

### 5.2 Diagramme
{Diagrammes : Mermaid `classDiagram` ou `flowchart` pour l'architecture, `erDiagram` pour les données (skill `mermaid-erd`), ou `excalidraw-diagram` pour les schémas visuels complexes.}

### 5.3 Dépendances
{Packages NuGet, projets référencés, services externes.}
```

> **Règle** : décrire l'organisation, pas l'implémentation.

### Section 6 — Configuration

```markdown
## 6. Configuration

### 6.1 Enregistrement DI
{Comment enregistrer le composant dans le container.}

### 6.2 Options
{Classes de configuration, valeurs par défaut, validation.}
```

### Section 7 — Guide d'utilisation (consumer)

```markdown
## 7. Guide d'utilisation

### 7.1 Installation
{Package à référencer, version minimale.}

### 7.2 Exemples d'utilisation
{Exemples de code concrets et compilables montrant les cas d'usage principaux.}

### 7.3 Patterns recommandés
{Bonnes pratiques pour utiliser le composant.}

### 7.4 Anti-patterns
{Ce qu'il ne faut PAS faire.}
```

### Section 8 — Contraintes et limitations

```markdown
## 8. Contraintes et limitations

### 8.1 Contraintes techniques
{Versions .NET requises, dépendances obligatoires.}

### 8.2 Limitations connues
{Ce que le composant ne supporte pas (encore).}

### 8.3 Dette technique
{Points à améliorer identifiés.}
```

### Section 9 — Guide de test

```markdown
## 9. Guide de test

### 9.1 Stratégie de test
{Comment tester le composant : unit, intégration.}

### 9.2 Fixtures et helpers
{Utilitaires de test fournis par le composant.}
```

### Section 10 — Évolution et migration

```markdown
## 10. Évolution

### 10.1 Roadmap
{Évolutions prévues ou souhaitées.}

### 10.2 Guide de migration
{Si applicable : comment migrer depuis une version précédente.}
```

### Section 11 — Intégrations

```markdown
## 11. Intégrations

### 11.1 Composants liés
{Autres composants qui dépendent de ou sont utilisés par celui-ci.}

### 11.2 Événements
{Events émis ou consommés, le cas échéant.}
```

### Section 12 — Glossaire (optionnel)

```markdown
## 12. Glossaire
{Termes techniques spécifiques au composant.}
```

## Règles de rédaction

- Utiliser l'impératif pour les instructions
- Chaque section commence par une phrase expliquant **pourquoi** elle est importante
- Les exemples de code doivent être **compilables** (types réels, imports explicites)
- Les signatures d'interface incluent les XML docs
- Pas de corps de méthode dans la documentation — uniquement les signatures
- Marquer les sections non applicables avec "N/A — {justification}"

## Notes

- Ce template est auto-suffisant — pas de fichier de référence séparé nécessaire
- Pour des exemples concrets, consulter les specs existantes dans `docs/technical-specifications/` du projet cible
- Les diagrammes utilisent skill `mermaid-erd` (MCD), skill `mermaid-diagram` (flowchart/class avec comparaison multi-layout), ou `excalidraw-diagram` (schémas visuels complexes)
