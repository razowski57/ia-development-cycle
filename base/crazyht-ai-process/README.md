# Base de départ : skills du paquet `crazyht-ai-process-setup`

> **Ce que c'est** : une copie **à l'identique** des 42 skills publiés dans le paquet npm `crazyht-ai-process-setup`, gardée comme **base de départ** pour écrire nos propres skills.
> **Ce que ce n'est pas** : des skills prêts à installer tels quels dans un dépôt d'équipe. Beaucoup portent les conventions d'une stack précise (voir la partie 3).

---

## 1. Provenance

| | |
|---|---|
| Paquet | [`crazyht-ai-process-setup`](https://www.npmjs.com/package/crazyht-ai-process-setup) |
| Version | 0.3.2 (publiée le 2026-12-09) |
| Source | [github.com/Crazyht/ai-process](https://github.com/Crazyht/ai-process), dossier `payload/skills/` |
| Archive | `crazyht-ai-process-setup-0.3.2.tgz`, SHA-256 `81001c83f7bc52fb3d265eb4c18fa5a0706b8fe9997d186f574d3aefea25fd29` |
| Récupération | 2026-12-23, avec `npm pack --ignore-scripts` (aucun script du paquet exécuté) |
| Licence | Apache-2.0, voir [LICENSE](LICENSE). Toute modification d'un fichier copié doit être signalée dans ce fichier (partie 5). |

Le dossier [skills/](skills/) est la copie brute de `payload/skills/`. Seul ce README a été ajouté.

## 2. Ce que le paquet fait d'autre

Le paquet contient aussi 20 agents (`payload/agents/`, noms proches du [catalogue des agents](../../04-catalogue-des-agents.md)), des configurations MCP (GitLab, Jira/Confluence, Kroki), un squelette de mémoire d'équipe et une CLI qui projette le tout vers Copilot, Claude Code et Codex. **Rien de cela n'est copié ici** : seuls les skills ont été demandés.

## 3. Tri pour un contexte .NET legacy + API, Kafka, Azure DevOps / Jenkins

| Verdict | Skills | Pourquoi |
|---|---|---|
| **Reprendre tel quel** | `shared-tdd`, `shared-subagent-driven-development`, `shared-review-protocol`, `shared-test-coverage-checklist`, `shared-architecture-review-checklist`, `shared-diagram-style`, `mermaid-diagram`, `mermaid-erd`, `c4-diagram`, `retro-spec-component`, `retro-spec-feature`, `migration-note`, `user-doc`, `shared-tech-spec`, `shared-techno-func-spec`, `tech-spec-scratch`, `tech-spec-from-ba`, `audit` | Méthodes et gabarits indépendants de la stack. `retro-spec-*` est particulièrement utile pour documenter le legacy avant de le découper. |
| **Adapter avant usage** | `dotnet-architecture`, `dotnet-clean-code`, `dotnet-testing`, `shared-dotnet-review-checklist`, `api-design`, `shared-security-checklist`, `shared-observability-code`, `shared-git-conventions`, `shared-pr-review-flow`, `devops-architecture` | Bonne structure, mais conventions d'une autre stack : .NET 10 / C# 12 (primary constructors, collection expressions, incompatibles avec le C# 7.3 de .NET Framework par défaut), xUnit + NSubstitute + Testcontainers, Keycloak, Vault, RabbitMQ, Aspire, GitLab (MR). À réécrire pour Kafka, OpenTelemetry, Azure DevOps, et à scinder en deux profils (legacy .NET Framework / nouvelles API). |
| **Hors contexte pour l'instant** | `react-architecture`, `react-clean-code`, `react-testing`, `shared-react-review-checklist`, `shared-a11y-checklist`, `shared-perf-front-checklist`, `gitlab-ci`, `k8s-deploy`, `argocd`, `shared-observability-ops` | Pas de front React, de GitLab CI ni de Kubernetes dans le périmètre connu. À garder comme modèles de structure. |
| **Outillage, avec précaution** | `doc-converter`, `excalidraw-diagram`, `skill-creator` | Contiennent des scripts Python. `doc-converter/scripts/ensure_pandoc.py` **télécharge un binaire pandoc depuis GitHub** : à faire valider par la sécurité ou à remplacer par un pandoc installé par l'IT. `excalidraw-diagram` charge des polices et des modules depuis des CDN. `skill-creator` sert à écrire et évaluer des skills, pas à travailler dans un dépôt d'équipe. |

## 4. Lien avec le kit vague 1

Le [kit vague 1](../../kit-vague-1/README.md) reste le point d'entrée. Ses deux skills recoupent cette base :

| Kit | Base | Relation |
|---|---|---|
| `doctrine-commune` | règles dispersées dans `shared-review-protocol` et les agents du paquet | Le kit les regroupe en un seul skill court. |
| `tdd-legacy-dotnet` | `shared-tdd` + `dotnet-testing` | Le kit ajoute ce que la base ne traite pas : tests de caractérisation, points de coupure, extraction hors de WinForms. `shared-tdd` peut être chargé en plus pour la loi d'airain et le cycle détaillé. |

## 5. Modifications apportées aux fichiers copiés

Aucune à ce jour. Quand un skill est adapté, le copier vers `kit-vague-1/skills/<nouveau-nom>/` plutôt que de le modifier ici, et noter la source dans son en-tête. Ce dossier reste ainsi une copie fidèle, facile à comparer avec une nouvelle version du paquet.
