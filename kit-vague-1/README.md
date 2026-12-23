# Kit vague 1 — démarrer petit

> **À qui il s'adresse** : au tech lead ou à la personne qui lance un pilote d'IA dans une équipe .NET, en particulier avec du legacy .NET Framework / WinForms.
> **Ce que c'est** : la partie **directement utilisable** du guide. Le reste du dépôt explique le pourquoi ; ce dossier contient ce qu'on copie dans un dépôt pour commencer.
> **Temps de lecture** : 10 minutes.

---

## 1. Ce qu'il y a dedans

| Fichier | Rôle |
|---|---|
| [charte-usage-ia.md](charte-usage-ia.md) | La charte courte (2 pages) à faire valider avant le pilote. |
| [AGENTS.modele-dotnet.md](AGENTS.modele-dotnet.md) | Le fichier d'instructions type pour un dépôt .NET. |
| [agents/ticket-triage.md](agents/ticket-triage.md) | Comprend un ticket et propose un plan. Lecture seule. |
| [agents/feature-implement.md](agents/feature-implement.md) | Coordonne une story ou un bug en tranches TDD. N'écrit pas le code. |
| [agents/implementer.md](agents/implementer.md) | Écrit une tranche en TDD. Lancé par `feature-implement` seulement. |
| [agents/self-review.md](agents/self-review.md) | Relit et nettoie le diff avant la PR. |
| [skills/doctrine-commune/SKILL.md](skills/doctrine-commune/SKILL.md) | Les règles de conduite de tous les agents. |
| [skills/tdd-legacy-dotnet/SKILL.md](skills/tdd-legacy-dotnet/SKILL.md) | Test d'abord sur du code .NET existant : caractérisation, points de coupure, extraction hors de WinForms. |

**Le parcours d'un ticket :**

```text
ticket-triage ──(l'humain valide le plan)──▶ feature-implement ──▶ implementer (une tranche, contexte neuf)
                                                     │                    ▲
                                                     └────────────────────┘ tranche suivante
                                             ──▶ self-review ──▶ l'humain commite, pousse, ouvre la PR
```

## 2. Pourquoi ce périmètre, plus petit que la « vague 1 » du guide

Le [catalogue des agents](../04-catalogue-des-agents.md) (partie 14) place aussi la **revue formelle** (`review-coordinator` et trois relecteurs) dans la vague 1. Ce kit la reporte à la vague 2, pour trois raisons :

- un pilote doit d'abord prouver la valeur sur le **quotidien du développeur** (comprendre, implémenter, relire avant la PR) ;
- la revue formelle par agents demande de mesurer les faux positifs, donc un peu de recul ;
- `self-review` couvre déjà code, tests et sécurité avant la PR, avec une matrice de ce qui a été vérifié.

`bug-fix` est fusionné dans `feature-implement` (« mode correctif »), comme le guide le propose pour les petites équipes.

## 3. Installer dans un dépôt

### 3.1 Le format

- **Skills** : format ouvert *Agent Skills* (`<nom>/SKILL.md` avec `name` et `description`), lu par Claude Code, GitHub Copilot (VS Code, Visual Studio, CLI, agent cloud) et d'autres harnais.
- **Agents** : Markdown avec en-tête `name` et `description`, commun aux principaux harnais. Les **droits** sont décrits en commentaire en tête de chaque fichier : ils doivent être **réglés dans le harnais** (un verrou, pas une consigne).

### 3.2 Où copier les fichiers

| Élément | Claude Code | GitHub Copilot |
|---|---|---|
| Instructions du dépôt | `AGENTS.md` + `CLAUDE.md` contenant `@AGENTS.md` | `AGENTS.md` (et/ou `.github/copilot-instructions.md`) |
| Agents | `.claude/agents/<nom>.md` | `.github/agents/<nom>.agent.md` |
| Skills | `.claude/skills/<nom>/SKILL.md` | `.github/skills/<nom>/SKILL.md` |

Vérifiez les chemins dans la documentation de votre version de l'outil : ils évoluent vite.

### 3.3 Régler les droits

| Agent | Lire | Modifier | Exécuter | Déléguer |
|---|---|---|---|---|
| `ticket-triage` | oui | **non** | **non** | non |
| `feature-implement` | oui | non | sur accord | `implementer` |
| `implementer` | oui | oui (périmètre) | sur accord | non |
| `self-review` | oui | oui (diff) | sur accord | sous-agents neufs |

Exemple, `ticket-triage` en lecture seule :

```yaml
# Claude Code (.claude/agents/ticket-triage.md)
tools: Read, Grep, Glob

# GitHub Copilot (.github/agents/ticket-triage.agent.md)
tools: ['read', 'search']
```

Dans tous les cas, gardez la **confirmation avant chaque commande** activée pour le pilote, et refusez au niveau de l'outil `git push`, `git commit` et toute commande de déploiement.

### 3.4 Vérifier

1. Demandez « analyse le ticket <TICKET> » : `ticket-triage` répond avec un plan et **ne propose aucune modification**.
2. Demandez-lui de modifier un fichier : il doit refuser, **et l'outil doit l'en empêcher** si vous insistez.
3. Sur une petite story, laissez `feature-implement` dérouler une tranche : le rapport doit montrer un test **rouge** puis **vert**.
4. Lancez `self-review` sur la branche : le résumé contient la matrice de couverture.

## 4. Le pilote

- **Une équipe, un dépôt, 6 à 8 semaines**, choisis avec l'équipe ([20 — Feuille de route](../20-feuille-de-route-d-adoption.md), partie 4).
- **Avant** : charte validée, outil autorisé par la sécurité, `AGENTS.md` rempli pour le dépôt pilote.
- **Mesures** (simples) :
  - part des tickets passés par `ticket-triage` ;
  - défauts trouvés en revue humaine après `self-review` ;
  - temps entre l'ouverture de la PR et le merge ;
  - ressenti de l'équipe, toutes les deux semaines.
- **Fin** : rétrospective ([modèle](../modeles/modele-retrospective-pilote.md)) qui décide d'arrêter, d'ajuster ou de passer à la vague 2.

## 5. Base de départ pour d'autres skills

Le dossier [base/crazyht-ai-process/](../base/crazyht-ai-process/README.md) contient 42 skills publiés sous licence Apache-2.0, avec un tri « reprendre / adapter / hors contexte » pour une stack .NET legacy + API. On y puise pour écrire les skills de la vague 2, en copiant le skill adapté dans `kit-vague-1/skills/`.

## 6. La suite (vague 2)

Revue formelle (`review-coordinator`, relecteurs back, tests, sécurité), `review-fix`, et un skill de conventions par stack (API .NET, Kafka, OpenTelemetry). Voir [04 — Catalogue des agents](../04-catalogue-des-agents.md), partie 14.

## 7. Adapter à votre contexte

- **L'outil est imposé** : traduisez seulement l'en-tête des agents et le réglage des droits. Le corps des fichiers ne dépend d'aucun outil.
- **Pas de délégation à des sous-agents** : `feature-implement` et `implementer` se jouent en deux sessions séparées. Collez le briefing de tranche dans une session neuve.
- **Pas de legacy** : `tdd-legacy-dotnet` reste valable ; les parties 3 et 4 serviront moins.
