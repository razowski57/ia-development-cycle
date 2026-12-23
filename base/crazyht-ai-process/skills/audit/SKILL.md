---
name: audit
description: Effectuer un audit global d'un repo (architecture, qualité code, tests, sécurité, dépendances, CI/CD, documentation) avec scoring par catégorie et plan d'action priorisé. Utilise ce skill quand l'utilisateur veut auditer un projet, évaluer la santé d'un repo, ou obtenir un diagnostic complet. Se déclenche aussi pour "audit du repo", "santé du projet", "évaluer la qualité", "diagnostic technique", "dette technique".
---

# Audit de Repository

Skill d'audit global qui évalue la santé technique d'un repository et produit un rapport structuré avec scoring et plan d'action.

## Différence avec la review

| | Review (famille `review`) | Audit |
|--|---|---|
| **Périmètre** | Diff, fichier, ou module | Repo complet |
| **Focus** | Qualité du code modifié | Santé globale du projet |
| **Output** | Liste de findings | Score par catégorie + plan d'action |
| **Fréquence** | À chaque PR/modification | Périodique (mensuel, trimestriel) |

## Workflow

### Étape 1 — Scan initial

Utiliser l'agent `agents/repo-scanner.md` pour collecter les métriques :

1. **Structure** — identifier la solution, les projets, le monorepo
2. **Stack** — détecter les langages, frameworks, versions
3. **Dépendances** — lister tous les packages avec versions
4. **Tests** — identifier les projets de test, frameworks, coverage
5. **CI/CD** — chercher les fichiers de pipeline (.gitlab-ci.yml, Dockerfile, etc.)
6. **Documentation** — README, docs/, CLAUDE.md, specs techniques

### Étape 1b — Chargement des règles du repo

Avant l'analyse, chercher les instructions spécifiques au repo :

1. **`.github/copilot-review-instructions.md`** — règles de review, faux positifs, conventions spécifiques
2. **`.github/copilot-instructions.md`** — contexte du repo (stack, patterns)
3. **`.github/review-rules.md`** — règles custom d'audit/review (si présent)
4. **`CLAUDE.md`** — instructions Claude Code spécifiques

Ces fichiers sont la **source de vérité locale** — ils priment sur les règles génériques des skills si conflit. Les intégrer dans les critères d'évaluation de chaque catégorie.

### Étape 2 — Analyse par catégorie

> **Règle d'exhaustivité** : chaque fichier du repo doit être scanné. Pas de sampling ni d'extrapolation — les issues sont identifiées fichier par fichier. Le scan initial (étape 1) fournit la liste complète des fichiers à analyser.

Pour chaque catégorie, consulter les skills spécialisés :

| Catégorie | Skills de référence | Quoi vérifier |
|-----------|--------------------|----|
| Architecture | `dotnet-architecture`, `react-architecture` | Structure, couches, dépendances, patterns |
| Qualité code | `dotnet-clean-code`, `react-clean-code` | Conventions, nommage, formatage, patterns |
| Tests | `dotnet-testing`, `react-testing` | Couverture, qualité, frameworks, patterns |
| API | `api-design` | Conventions REST, Problem Details, OpenAPI |
| Sécurité | OWASP, secrets, configs | Secrets exposés, injections, auth, CORS |
| Dépendances | Packages, versions | Obsolètes, vulnérabilités, inutilisées |
| CI/CD | Pipelines, Docker, Helm | Qualité pipeline, tests auto, déploiement |
| Documentation | README, specs, docs | Présence, qualité, à jour |

### Étape 3 — Scoring

Attribuer une note A/B/C/D à chaque catégorie :

| Note | Critère |
|------|---------|
| **A** | Excellent — conforme aux conventions, pas de dette notable |
| **B** | Bon — quelques écarts mineurs, facilement corrigeables |
| **C** | Moyen — écarts significatifs, dette technique identifiée |
| **D** | Insuffisant — violations majeures, risques élevés |

### Étape 4 — Plan d'action

Prioriser les actions par impact/effort :

```
Impact élevé + Effort faible   → Faire en premier (quick wins)
Impact élevé + Effort élevé    → Planifier dans le sprint
Impact faible + Effort faible  → Faire quand possible
Impact faible + Effort élevé   → Reporter ou abandonner
```

### Étape 5 — Rédaction du rapport

Produire le rapport → lire `references/audit-report-template.md`

## Output

Le rapport est produit en **Markdown** suivant la structure de `references/audit-report-template.md`.

| Élément | Détail |
|---------|--------|
| **Format** | Markdown (.md) |
| **Langue** | Français (texte), anglais (code, noms techniques) |
| **Emplacement** | `docs/audits/{date}-audit.md` dans le repo cible |
| **Contenu** | Informations repo, score global par catégorie (A/B/C/D), détail par catégorie (points forts + issues + recommandations), plan d'action priorisé (quick wins en premier), conclusion |

Le rapport doit être **autosuffisant** — lisible par quelqu'un qui ne connaît pas le projet. Chaque issue cite les fichiers ou patterns concernés, pas de généralités.

## Rationalisations courantes (excuse → réfutation)

La pression d'instruction (« va vite », « regarde juste les fichiers principaux », « un
échantillon suffit ») ne lève jamais la règle d'exhaustivité. Quand tu t'entends formuler
une de ces excuses, **arrête-toi** :

| Excuse | Réfutation |
|--------|-----------|
| « J'ai regardé l'essentiel / les fichiers principaux » | C'est de la **troncature silencieuse**. La dette se cache dans les coins, pas dans les fichiers en vue. Scanne le repo **complet** — ou déclare explicitement le périmètre exclu. |
| « Cet échantillon est représentatif, je généralise » | Un score extrapolé depuis un échantillon est une fiction chiffrée. Les issues sont identifiées **fichier par fichier** — pas de moyenne inventée. |
| « Je mets B à cette catégorie, ça paraît correct » | Une note **sans preuve** (fichiers/patterns cités) n'est pas un audit, c'est une impression. Chaque note s'appuie sur des constats vérifiables. |
| « Le repo est gros, je ne peux pas tout couvrir » | Alors tu l'**annonces** : tu listes les zones non scannées et tu ne notes pas ce que tu n'as pas vu. La taille ne justifie pas un score gonflé. |
| « La sécurité a l'air OK, je passe vite » | « A l'air OK » n'est pas un constat. Secrets, injections, CORS, auth se **vérifient**, sinon la catégorie reste « non évaluée », pas « bonne ». |
| « Pas de plan d'action, le score parle de lui-même » | Un audit sans actions priorisées par impact/effort n'est pas actionnable. Le score sans quick wins ne fait avancer personne. |

## Red flags (signaux d'alarme — t'arrêter et corriger)

- Tu produis un score **sans avoir scanné chaque fichier** (échantillonnage implicite).
- Une note A/B/C/D **sans fichiers ni patterns cités** en preuve.
- Une catégorie « bonne » sur une simple impression, sans vérification réelle.
- Une généralisation à partir d'un sous-ensemble (« le reste doit être pareil »).
- Des zones non couvertes **non déclarées** dans le rapport.
- Un rapport sans **plan d'action priorisé** par impact/effort.
- Tu présentes l'audit comme « complet » alors que des parties n'ont pas été analysées.

## Vérification (preuves exigées avant de dire « fait »)

Ne conclus pas tant que tu ne peux pas affirmer, preuves à l'appui :

1. **Chaque fichier du repo a été scanné** — pas de sampling, pas d'extrapolation.
2. Chaque note de catégorie s'appuie sur des **fichiers/patterns cités** concrets.
3. La sécurité a été **vérifiée** (secrets, injections, auth, CORS), pas supposée.
4. Le rapport contient un **plan d'action priorisé** par impact/effort (quick wins d'abord).
5. **Les zones non couvertes sont listées explicitement**, avec la raison — jamais de
   troncature silencieuse (cohérent avec la doctrine « en cas de doute, demande »).

## Agents

- `agents/repo-scanner.md` — agent spécialisé pour le scan initial du repo

## Références

- `references/audit-report-template.md` — structure du rapport d'audit
