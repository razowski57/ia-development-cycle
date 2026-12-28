---
name: shared-git-conventions
description: Conventions Git de l'équipe — messages de commit (Conventional Commits FR), nommage de branche, gabarit de description de MR/PR. Utilise avant de committer, créer une branche ou ouvrir une MR/PR, et pour relire qu'un historique respecte la norme.
---

# Conventions Git

Norme **obligatoire** pour tout commit, toute branche et toute MR/PR — humains comme agents. Elle homogénéise l'historique, autorise l'auto-changelog et rend les revues plus rapides. Source de vérité unique : ce skill. Enforcement automatisé : `commitlint` + validation du nom de branche en CI (voir « Enforcement »).

## Messages de commit — Conventional Commits (français)

Format : `type(scope): description`

- **type** (obligatoire) : un seul parmi `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`.
- **scope** (optionnel) : périmètre touché, en minuscules (`auth`, `api`, `ci`, nom de module/skill). Entre parenthèses.
- **description** (obligatoire) : en **français**, à l'**impératif présent**, **minuscule** au début, **sans point final**. En-tête ≤ **72 caractères**.

Exemples :

```
feat(auth): ajoute le rafraîchissement du token
fix(api): corrige le null sur la liste vide
docs(readme): clarifie l'étape d'installation
refactor(excalidraw): déporte les blocs lourds vers references/
```

### Corps et footer (optionnels)

- Ligne vide après l'en-tête, puis le corps explique le **pourquoi** (pas le comment), à l'impératif.
- Lien ticket en footer : `Refs: PROJ-123` (ou `Closes: PROJ-123`).
- Finding de review fermé : footer `Corrige: SEC-1` — l'identifiant `DIM-n` du finding, **un footer
  par finding fermé**. Obligatoire pour tout commit qui répond à un commentaire de review de PR/MR :
  c'est ce qui permet au reviewer de rapprocher chaque commit du finding qu'il ferme, et de voir ce
  qui reste ouvert. `Refs:`/`Closes:` restent réservés aux tickets — les deux peuvent coexister.
- Rupture de compatibilité : footer `BREAKING CHANGE: <explication>` (déclenche un bump majeur).

```
feat(api): impose l'en-tête X-Tenant sur /orders

Le multi-tenant exige un tenant explicite ; l'inférence par le sous-domaine
était ambiguë derrière le proxy.

Refs: PROJ-412
BREAKING CHANGE: les appels sans X-Tenant reçoivent désormais un 400.
```

### Red flags (à refuser en revue)

- En-tête en anglais, ou commençant par une majuscule, ou finissant par un point.
- `type` absent ou hors liste, en-tête > 72 caractères.
- Description vague : `fix: bug`, `wip`, `divers`, `update`, `maj`. Dis **ce qui change**.
- Un commit qui répond à un commentaire de review sans footer `Corrige: <DIM-n>` — le reviewer ne
  peut plus rapprocher le commit du finding fermé.

### Granularité — commits courts et atomiques

Un commit = **un seul changement logique**, qui compile et garde les tests verts. Préfère
plusieurs petits commits à un fourre-tout : si l'en-tête a besoin d'un « et » (ou d'un `+`)
pour se décrire, le commit est trop gros — découpe-le.

- **Sépare les natures.** Un `refactor` ne voyage pas avec le `feat`/`fix` qu'il prépare :
  commit le refactor d'abord, le comportement dessus. Le reformatage automatique va dans son
  propre `style:`, jamais mêlé à un changement de comportement (sinon le vrai diff se noie).
- **Révocable seul.** Chaque commit doit pouvoir être `git revert` sans casser le build ni
  emporter un changement sans rapport.
- **Commit par étape livrable** : une tranche, un critère, une correction = un commit. En
  développement par tranches (cf. `us-implement`), un commit par tranche est la bonne maille.

Red flags : un commit qui touche tout pour plusieurs raisons ; un en-tête avec « et »/« + » ;
refactor et changement de comportement dans le même commit ; un `wip` qu'on « nettoiera après ».

## Nommage de branche — `type/TICKET-description`

Format : `type/TICKET-description-en-kebab-case`

- **type** : même vocabulaire que les commits (`feat`, `fix`, `hotfix`, `chore`, `docs`, `refactor`, `perf`, `test`, `ci`, `build`).
- **TICKET** : référence Jira en majuscules (`PROJ-123`). Obligatoire ; sans ticket, crée-le d'abord.
- **description** : 2-5 mots en `kebab-case` minuscule.

Exemples : `feat/PROJ-123-refresh-token`, `fix/PROJ-45-null-list`, `hotfix/PROJ-77-login-500`.

Cas particuliers :

- `release/<version>` en SemVer : `release/1.4.0`.
- `main` et `develop` sont **protégées** : aucun commit direct, toujours via MR.

## Description de MR/PR — gabarit imposé

Toute MR/PR reprend ces sections (gabarit projeté dans chaque repo) :

- **Contexte** — le problème ou besoin, et le pourquoi.
- **Changements** — ce que fait la MR, en puces.
- **Ticket lié** — `Refs: PROJ-123`.
- **Tests effectués** — commandes lancées + résultat (preuve, pas affirmation).
- **Risques & rollback** — impacts, plan de retour arrière.
- **Checklist** — conventions respectées, doc/tests à jour, pas de secret.

Règles : titre de MR au format Conventional Commits (le squash-merge en fait le message final) ; MR petite et mono-sujet (cf. §Découpage) ; ≥ 1 approbation + pipeline vert avant merge.

## Découpage — une MR/PR = un sujet

Une MR/PR porte **un seul sujet**, livrable et révisable seul. **Un fix et une nouvelle
fonctionnalité = deux MR**, sur deux branches — jamais le même lot.

Pourquoi : revue plus rapide et ciblée, rollback chirurgical, changelog net (une intention =
une entrée), et un blocage sur l'un (review en attente, CI rouge) ne retient pas l'autre.

**Conseille le découpage au dev _avant_ de commencer** dès qu'une demande mélange plusieurs
intentions (« ajoute ce fix _et_ cette feature », plusieurs sujets non liés) : propose les
branches/MR distinctes et confirme le plan. Le dire au départ coûte une phrase ; le découvrir
en ouvrant la MR coûte un re-découpage.

Comment découper :

- **par intention** : `fix/…` d'un côté, `feat/…` de l'autre — la nature prime ;
- **par dépendance** : si la feature a besoin d'un refactor, sors le `refactor/…` en MR
  préalable (mergée d'abord), puis la feature sur sa base — ou des MR empilées ;
- **par taille** : une feature trop grosse se tranche par couche ou par critère d'acceptation,
  chaque tranche révisable seule.

Exception : un changement réellement **indissociable** (le fix vit dans le code même de la
feature et n'a aucun sens séparé) reste dans une seule MR — mais c'est l'exception qui se
justifie en une ligne, pas le défaut.

## Enforcement

- **commitlint** (`commitlint.config.mjs` projeté) valide chaque message contre cette norme.
- Le job CI `commit-lint` (template `ci-templates/commit-lint.gitlab-ci.yml`) rejette les commits non conformes **et** les noms de branche hors format sur chaque MR.
- Le gabarit de MR/PR est projeté dans le repo (`.gitlab/merge_request_templates/Default.md`, `.github/pull_request_template.md`).

## Mode dégradé

Si le push ou la création de MR est indisponible (permission refusée, MCP absent, réseau) : prépare branche + commits **locaux** au bon format, puis affiche les étapes manuelles exactes (`git push -u origin <branche>` puis ouvrir la MR avec le gabarit) plutôt que d'échouer.
