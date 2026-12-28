# skills/

Connaissance agnostique : un dossier par skill (`SKILL.md` + `references/`, `agents/`…).

**Source de vérité : ce repo** — les 26 skills ont été importés depuis `Crazyht/Claude-Skills` le 2026-06-10 ; toute évolution passe désormais par MR ici. Le repo d'origine contient aussi des `evals/` par skill, à rapatrier dans `evals/` (architecture §9).

Projection : seuls les skills **référencés par les agents projetés** sont embarqués dans un repo cible (après filtrage `stacks` — voir `build/stacks-map.yaml` : un skill non mappé est agnostique). Optimisation (tokens, couverture) **après** la mise en place des evals, jamais avant.

## Convention de nommage

Deux familles :

- **Skills tâches** — autonomes, produisent un livrable seuls (`dotnet-clean-code`, `audit`, `tech-spec-scratch`, `mermaid-*`…). Pas de préfixe.
- **Skills composants — préfixe `shared-`** — briques réutilisables, **non autonomes**, composées par des agents ou d'autres skills : canons partagés writer↔reviewer (`shared-security-checklist`, `shared-dotnet-review-checklist`, `shared-react-review-checklist`, `shared-architecture-review-checklist`, `shared-test-coverage-checklist`, `shared-a11y-checklist`, `shared-perf-front-checklist`, `shared-observability-code`, `shared-observability-ops`), templates de document (`shared-tech-spec`, `shared-techno-func-spec`) et méthodes de process (`shared-tdd`, `shared-subagent-driven-development`, `shared-review-protocol`). Le préfixe les regroupe dans `ls` et les rend identifiables dans les `skills:` des agents.

## Quel skill quand (index)

| Intention | Skills |
|---|---|
| **Concevoir** (architecture, specs, migration) | `dotnet-architecture`, `react-architecture`, `api-design`, `devops-architecture`, `tech-spec-scratch`, `tech-spec-from-ba`, `retro-spec-component`, `retro-spec-feature`, `shared-tech-spec`, `shared-techno-func-spec`, `migration-note` |
| **Coder** (implémenter) | `shared-tdd` (test-first, **toujours**), `shared-subagent-driven-development` (exécuter un plan), `dotnet-clean-code`, `react-clean-code` |
| **Tester** | `dotnet-testing`, `react-testing` |
| **Canons transverses** (writer ↔ reviewer) | `shared-security-checklist`, `shared-dotnet-review-checklist`, `shared-react-review-checklist`, `shared-architecture-review-checklist`, `shared-test-coverage-checklist`, `shared-a11y-checklist`, `shared-perf-front-checklist`, `shared-observability-code` |
| **Déployer / plateforme** | `k8s-deploy`, `argocd`, `gitlab-ci`, `shared-observability-ops` |
| **Réviser / auditer** | `shared-review-protocol` (méthode commune : postures, délégation, matrice de couverture, sévérité), `shared-architecture-review-checklist` (plancher d'architecture + format de restitution), `audit` (la review de diff vit dans la famille d'agents `review`) |
| **Diagrammes** | `shared-diagram-style` (canon), `mermaid-diagram`, `mermaid-erd`, `c4-diagram` (architecture), `excalidraw-diagram` |
| **Documenter** | `user-doc`, `doc-converter` |
| **Méta** (outiller les skills) | `skill-creator` |

> Règle de déclenchement : le `description` de chaque skill porte ses mots-clés (triggering). Cet index
> sert la **découverte humaine** ; un agent charge les skills listés dans son frontmatter `skills:`.
