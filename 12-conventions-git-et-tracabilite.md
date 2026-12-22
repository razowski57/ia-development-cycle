# Conventions Git et traçabilité

> **À qui s'adresse ce document** : à toutes celles et ceux qui committent, nomment des branches ou ouvrent des PR — développeurs, architectes, et agents IA via leur consigne ; aux relecteurs qui veulent rapprocher un commit d'un ticket ou d'un finding de revue ; aux responsables d'équipe qui doivent choisir et outiller les conventions.
>
> **Ce que vous saurez après l'avoir lu** : pourquoi des conventions strictes deviennent indispensables quand des agents écrivent du code ; la norme de message de commit (Conventional Commits) et ses footers `Refs:`, `Closes:`, `Corrige:`, `BREAKING CHANGE:` ; comment nommer une branche ; ce que doit contenir une PR ; comment découper le travail ; quelle stratégie de fusion choisir et ce qu'elle change pour la traçabilité ; comment outiller ces règles pour qu'elles ne dérivent pas ; qui, de l'agent ou de l'humain, fait quel geste git.
>
> **Temps de lecture** : 30 à 35 minutes.

## Sommaire

1. [En bref](#1-en-bref)
2. [Pourquoi des conventions strictes avec des agents](#2-pourquoi-des-conventions-strictes-avec-des-agents)
3. [Les messages de commit](#3-les-messages-de-commit)
4. [La granularité des commits](#4-la-granularité-des-commits)
5. [Les branches](#5-les-branches)
6. [La pull request](#6-la-pull-request)
7. [La stratégie de fusion](#7-la-stratégie-de-fusion)
8. [Découper le travail](#8-découper-le-travail)
9. [Outiller les conventions](#9-outiller-les-conventions)
10. [Qui fait quoi entre agents et humains](#10-qui-fait-quoi-entre-agents-et-humains)
11. [La chaîne de traçabilité](#11-la-chaîne-de-traçabilité)
12. [Le mode dégradé](#12-le-mode-dégradé)
13. [Pièges fréquents](#13-pièges-fréquents)
14. [Adapter à votre contexte](#14-adapter-à-votre-contexte)
15. [Pour aller plus loin](#15-pour-aller-plus-loin)

---

## 1. En bref

- Les messages de commit suivent **Conventional Commits** : `type(scope): description`, à l'impératif, **72 caractères au plus**, sans point final. Le **corps** explique le **pourquoi**. La **langue** (français ou anglais) est une décision d'équipe, prise une fois et outillée.
- Les **footers** relient le commit à son contexte : `Refs: PROJ-123` (ticket), `Closes: PROJ-123` (le commit termine le ticket), `Corrige: P1-BACK-2` (le commit ferme un finding de revue, **un footer par finding**), `BREAKING CHANGE:` (rupture de compatibilité).
- **Un commit = un changement logique**, qui compile et garde les tests verts. En développement par tranches : **un commit par tranche**.
- Les branches se nomment `type/PROJ-123-description-courte`. La branche principale (et la branche d'intégration, si votre modèle en a une) est **protégée** : tout passe par une PR.
- Une PR : **titre conventionnel**, **gabarit** de description versionné, **un seul sujet**, **au moins une approbation et une CI verte** avant fusion.
- La **stratégie de fusion** (squash, commit de merge, rebase) est une **décision à prendre** : elle détermine si les footers `Corrige:` restent lisibles dans l'historique de la branche principale.
- Les conventions annoncées sont **outillées** (G5) : lint des messages de commit et des noms de branche **en hook et en CI**, gabarit de PR versionné, vérification du lien ticket. Une règle non outillée dérive.
- **Les agents proposent, l'humain commite, pousse et ouvre la PR** (P1).
- Le résultat attendu : depuis n'importe quel commit de production, on remonte au **ticket**, à la **PR**, aux **findings** de revue et aux **tests** — et inversement.

---

## 2. Pourquoi des conventions strictes avec des agents

Trois besoins rendent une norme git commune plus importante encore quand des agents participent à l'écriture du code.

| Besoin | Ce que la convention apporte | Pourquoi c'est plus critique avec des agents |
|---|---|---|
| **Un historique lisible** | Un en-tête typé (`feat`, `fix`, `refactor`…) dit en un coup d'œil la nature du changement ; le corps dit **pourquoi**. | Les agents produisent beaucoup de petits changements. Sans format commun, l'historique devient illisible, et le « pourquoi » reste enfermé dans des conversations qui ne sont pas versionnées. |
| **Le suivi finding ↔ correction** | Le footer `Corrige: <id>` relie chaque commit au finding de revue qu'il ferme. | La revue assistée produit des dizaines de findings identifiés (`BACK-3`, `SEC-1`…). Sans ce lien, le relecteur ne sait pas ce qui reste ouvert ([09 — Revue de code assistée](09-revue-de-code-assistee.md)). |
| **Le journal des changements automatique** | Un type normalisé permet de générer le *changelog* et de calculer la version (SemVer) ; `BREAKING CHANGE:` signale une rupture. | Une description vague (« update », « wip ») d'un agent pressé ruinerait le changelog : la norme l'interdit, l'outillage le rejette. |

Un quatrième bénéfice est propre aux agents : **une convention écrite est une consigne exécutable**. Un agent qui connaît le skill `git-conventions` propose d'emblée des messages, des noms de branche et des descriptions de PR conformes. L'humain n'a plus qu'à relire.

---

## 3. Les messages de commit

### 3.1 L'en-tête

Format **Conventional Commits** (standard ouvert) :

```text
type(scope): description
```

| Élément | Règle | Exemples |
|---|---|---|
| **type** (obligatoire) | Un seul parmi la liste ci-dessous. | `feat`, `fix`, `test` |
| **scope** (facultatif) | Le périmètre touché, en minuscules, entre parenthèses : module, brique, couche. Liste fermée recommandée. | `(clients)`, `(facturation)`, `(catalogue-ui)` |
| **`!`** (facultatif) | Placé avant les deux-points, signale une rupture de compatibilité (en plus du footer `BREAKING CHANGE:`). | `feat(facturation)!: …` |
| **description** (obligatoire) | À l'**impératif présent**, **minuscule** au début, **sans point final**, dans la langue choisie par l'équipe. | `permet la modification des coordonnées d'un client` |
| **longueur** | En-tête de **72 caractères au plus**. | — |

Les types :

| Type | Quand l'utiliser | Effet sur la version (SemVer) |
|---|---|---|
| `feat` | Nouvelle fonctionnalité visible (endpoint, écran, règle métier). | mineure |
| `fix` | Correction d'un comportement fautif. | correctif |
| `docs` | Documentation seule (spec, analyse, commentaires de documentation). | — |
| `style` | Format pur, sans changement de comportement (reformatage automatique). | — |
| `refactor` | Restructuration sans changement de comportement. | — |
| `perf` | Amélioration de performance. | correctif |
| `test` | Ajout ou modification de tests seuls. | — |
| `build` | Build, dépendances, image de conteneur. | — |
| `ci` | Pipeline de CI. | — |
| `chore` | Maintenance diverse (outillage, mise à jour forcée d'une dépendance). | — |
| `revert` | Annulation d'un commit précédent. | selon le commit annulé |

Toute rupture (`!` ou `BREAKING CHANGE:`) déclenche une version **majeure**.

Exemples (produit fictif **Atlas**) :

```text
feat(clients): permet la modification des coordonnées d'un client
fix(clients): renvoie 404 quand le client modifié n'existe pas
refactor(clients-ui): partage le schéma du formulaire client
test(facturation): couvre l'arrondi des remises à la demi-unité
docs(catalogue): aligne la spec de l'import sur le code
build(front): régénère le client d'API des clients
ci(couverture): exclut le jeu de données de démonstration
```

### 3.2 La langue des messages : une décision à prendre

| Option | Pour | Contre |
|---|---|---|
| **A. Langue de l'équipe** (par exemple le français) | Corps du message plus précis ; cohérent avec les tickets et les specs ; plus accessible aux profils non techniques qui lisent l'historique. | Mélange possible avec les noms de code en anglais ; accents à gérer dans les outils ; moins lisible pour un contributeur externe. |
| **B. Anglais** | Standard de fait de l'écosystème ; homogène avec le code ; outils de changelog sans adaptation. | Corps souvent appauvri quand l'anglais n'est pas la langue de travail ; écart avec les tickets. |

**Recommandation** : choisir la **langue dans laquelle l'équipe écrit ses tickets et ses specs**, l'écrire dans le skill `git-conventions` et dans le fichier d'instructions du dépôt (G2), puis la **vérifier en CI** quand c'est possible (au minimum : refuser une majuscule initiale et un point final, ce qui attrape la plupart des messages rédigés « par défaut » dans une autre convention). Les **types** et les **clés de footer** restent identiques quelle que soit la langue : ce sont des jetons lus par des outils.

### 3.3 Le corps : le pourquoi

Après une **ligne vide**, le corps explique **pourquoi** le changement est fait — pas *comment* : le diff le montre. Lignes de 72 caractères environ.

```text
feat(clients): permet la modification des coordonnées d'un client

Le service clients corrigeait jusqu'ici les coordonnées par une demande
au support. La modification depuis la fiche supprime ce détour ; le
delta est historisé par le mécanisme transverse existant.

Refs: PROJ-123
```

Quand un commit applique des **décisions prises ailleurs** (arbitrage d'architecte, réponse de la PO, lot de revue), le corps les **cite** : le commit devient compréhensible sans la conversation d'origine.

```text
fix(clients): affiche un message quand rien n'a changé à l'enregistrement

Arbitrage de la PO sur CA-123-06 : pas de confirmation quand aucun champ
n'a changé, un message informatif suffit. Le patron commun des
formulaires est conservé.

Refs: PROJ-123
```

### 3.4 Les footers

Un **footer** est une ligne `Clé: valeur` en fin de message, après une ligne vide. **Une valeur par ligne** : les outils lisent les footers ligne à ligne.

| Footer | Rôle | Règle |
|---|---|---|
| `Refs: PROJ-123` | Lien vers le ticket concerné. | Obligatoire sur tout commit lié à un ticket. Plusieurs lignes si plusieurs tickets. |
| `Closes: PROJ-123` | Le commit **termine** le ticket. | À réserver au dernier commit d'un ticket. Attention : certaines forges ferment automatiquement le ticket à la fusion — vérifiez le comportement de la vôtre. |
| `Corrige: P1-BACK-2` | Le commit **ferme un finding de revue**. | **Un footer par finding fermé.** Obligatoire pour tout commit qui répond à un finding. Peut coexister avec `Refs:`. |
| `BREAKING CHANGE: <explication>` | Rupture de compatibilité. | Explique **ce qui casse** pour les appelants et comment migrer. |

**Identifiants de findings** : `DIM-n`, où `DIM` est la dimension de revue (`BACK`, `FRONT`, `TEST`, `SEC`, `ARCH`, `INT`, `PLAT`) et `n` un compteur propre au rapport. Sur une PR revue plusieurs fois, nous recommandons un **préfixe de passe** — `P2-SEC-1` — sinon `BACK-1` désignerait des findings différents à chaque passe. Les **lots** de corrections (`L1`…`Ln`) se citent dans le corps, pas en footer. Voir [09 — Revue de code assistée](09-revue-de-code-assistee.md).

Exemple de réponse à un lot de revue, fermant trois findings :

```text
fix(clients): valide le téléphone et journalise le refus de modification

Lot L2 de la passe 1 :
- le téléphone est normalisé avant validation, comme à la création ;
- un refus pour client inconnu est journalisé avec l'identifiant
  de corrélation, sans donnée personnelle.

Corrige: P1-BACK-2
Corrige: P1-BACK-4
Corrige: P1-TEST-1
Refs: PROJ-123
```

Exemple de rupture de compatibilité :

```text
feat(facturation)!: impose la devise à la création d'une facture

La devise était déduite du pays du client, ce qui échouait pour les
clients multi-pays. Elle devient un champ obligatoire de la requête.

Refs: PROJ-141
BREAKING CHANGE: POST /api/invoices sans champ « currency » renvoie
désormais 400 (Problem Details). Les appelants doivent l'ajouter.
```

### 3.5 Signaux d'alarme à refuser en revue

- [ ] En-tête hors convention : type absent ou hors liste, majuscule initiale, point final, plus de 72 caractères.
- [ ] Description vague : `fix: bug`, `wip`, `divers`, `update`, `maj`. Il faut dire **ce qui change**.
- [ ] Commit qui répond à un finding **sans** `Corrige:` ; plusieurs findings sur **une seule** ligne `Corrige:`.
- [ ] Commit lié à un ticket **sans** `Refs:`.
- [ ] Corps qui décrit le *comment* (paraphrase du diff) au lieu du *pourquoi*.
- [ ] Message manifestement généré et non relu (« This commit updates the code to improve… »).

---

## 4. La granularité des commits

**Un commit = un seul changement logique, qui compile et garde les tests verts.**

- **Test du « et »** : si l'en-tête a besoin d'un « et » ou d'un « + » pour se décrire, le commit est trop gros.
- **Séparer les natures** : un `refactor` part **avant** le `feat` ou le `fix` qu'il prépare ; le reformatage automatique va dans son propre commit `style`, jamais mêlé à un changement de comportement.
- **Annulable seul** : chaque commit doit pouvoir être annulé (`git revert`) sans casser le build ni emporter un changement sans rapport.
- **Un commit par étape livrable** : une tranche, un critère, une correction. En développement par tranches, **un commit par tranche** est la bonne maille ([10 — TDD et implémentation par tranches](10-tdd-et-implementation-par-tranches.md)). En réponse à une revue, **un commit par lot ou par finding**, avec ses `Corrige:`.
- **Pas de commit « wip » qu'on nettoiera après** sur une branche partagée. En local, on peut réécrire son historique avant de pousser (rebase interactif) ; après la publication d'une PR relue, on évite de réécrire ce que les relecteurs ont déjà vu.

Exemple pour PROJ-123 (un commit par tranche, proposé par `feature-implement`) :

```text
a1b2c3d feat(clients): ajoute la commande de modification d'un client
b2c3d4e feat(clients): applique la modification d'un client
c3d4e5f feat(clients): charge un client en mode suivi pour modification
d4e5f6a feat(clients): expose PUT /api/customers/{id}
e5f6a7b build(clients-ui): régénère le client d'API des clients
f6a7b8c refactor(clients-ui): partage le schéma du formulaire client
a7b8c9d feat(clients-ui): ajoute l'écran de modification d'un client
b8c9d0e feat(clients-ui): affiche « Modifier » sur la fiche client
```

---

## 5. Les branches

### 5.1 Le format

```text
type/PROJ-123-description-courte
```

| Élément | Règle |
|---|---|
| **type** | Même vocabulaire que les commits, plus `hotfix` : `feat`, `fix`, `hotfix`, `chore`, `docs`, `refactor`, `perf`, `test`, `ci`, `build`. |
| **ticket** | Référence du ticket **telle que l'outil de ticketing l'écrit** (en général en majuscules). **Obligatoire** : sans ticket, on le crée d'abord. |
| **description** | 2 à 5 mots en *kebab-case* (minuscules, mots séparés par des tirets), sans accent. |

Exemples :

```text
feat/PROJ-123-modification-client
fix/PROJ-130-filtre-segment-vide
refactor/PROJ-125-schema-formulaire-client
chore/PROJ-150-mise-a-jour-dependances
```

Cas particuliers :

- `release/1.4.0` : branche de stabilisation, version **SemVer complète** ;
- `hotfix/PROJ-160-…` : correctif urgent partant de la version en production ;
- branches **techniques sans ticket** (mise à jour automatique de dépendances, par exemple) : à autoriser explicitement par un motif dédié (`deps/…`) plutôt que par une tolérance générale.

Créer une branche depuis la branche d'intégration à jour :

```sh
git fetch origin
git switch -c feat/PROJ-123-modification-client origin/main
```

### 5.2 Les branches protégées

- La **branche principale** (`main`) — et la **branche d'intégration** si votre modèle de branches en a une (`develop`) — est **protégée** : aucun commit direct, aucune réécriture d'historique, tout passe par une PR.
- Les règles de protection se configurent dans la forge : nombre d'approbations, CI verte obligatoire, fils de discussion résolus, branche à jour avant fusion, interdiction du push forcé.
- Ces règles **ne sont pas visibles dans le dépôt** : documentez-les dans le fichier d'instructions du dépôt (G2) ou dans le dépôt de doctrine, pour que les agents et les nouveaux arrivants les connaissent.

Le choix du modèle de branches (développement sur tronc avec branches courtes, ou branche d'intégration distincte) relève de la stratégie DevOps : voir le skill `devops-architecture`.

---

## 6. La pull request

### 6.1 Le titre

Le titre de la PR suit le format **Conventional Commits** : `type(scope): description`. Selon la stratégie de fusion (section 7), il devient le message du commit de fusion ou du commit unique : il doit donc respecter les mêmes règles que l'en-tête d'un commit.

```text
feat(clients): permet la modification des coordonnées d'un client
```

### 6.2 La description : un gabarit versionné

Toute PR reprend les mêmes sections, fournies par un **gabarit versionné dans le dépôt**, à l'emplacement que votre forge lit automatiquement :

| Section | Contenu attendu |
|---|---|
| **Contexte** | Le problème ou le besoin, et le **pourquoi**. Lien vers l'analyse ou la spec. |
| **Changements** | Ce que fait la PR, en puces, par tranche ou par couche. |
| **Ticket lié** | `Refs: PROJ-123`. |
| **Tests effectués** | Commandes lancées et résultats (« commande · résultat brut · verdict ») ; table CA → tests ; ce qui n'est **pas** couvert. **Une preuve, pas une affirmation** (P11). |
| **Risques et retour arrière** | Impacts, migration de données, changement de contrat, plan de retour arrière. |
| **Assistance IA** | Agents utilisés, ce que l'humain a relu, décisions prises par l'humain (P13). |
| **Checklist** | Conventions respectées, documentation et tests à jour, pas de secret. |

Le gabarit prêt à copier, avec un exemple rempli, est dans [modeles/modele-description-pr.md](modeles/modele-description-pr.md).

### 6.3 Les règles de fond

- **PR petite et mono-sujet** (P8, voir section 8). Repère : une PR se relit en moins d'une heure.
- **Au moins une approbation humaine et une CI verte** avant fusion (P14). L'approbation d'un agent ne compte pas comme approbation.
- **Fils de discussion résolus** avant fusion ; un fil se résout par un commit `Corrige:` ou par une réponse argumentée, jamais par un simple clic.
- Les findings de revue se traitent **lot par lot**, avec un footer `Corrige:` par finding fermé, puis une **re-revue** du diff entier ([09 — Revue de code assistée](09-revue-de-code-assistee.md)).
- Une PR **ouverte par un humain** porte la responsabilité de son contenu, même s'il a été produit par un agent.

---

## 7. La stratégie de fusion

C'est une **décision à prendre**, et elle a un impact direct sur la traçabilité des corrections de revue.

| Option | Ce que devient l'historique | Pour | Contre | Impact sur `Corrige:` et `Refs:` |
|---|---|---|---|---|
| **A. Squash** (tous les commits de la PR fusionnés en un seul) | Un commit par PR sur la branche principale. | Historique principal très lisible ; un commit = une PR = une entrée de changelog ; annulation d'une PR en un geste. | Perte de la granularité (tranches, lots) ; `git bisect` moins fin ; les messages intermédiaires disparaissent de la branche principale. | Les footers des commits intermédiaires **disparaissent**, sauf s'ils sont **agrégés** dans le message final. Exige une discipline (ou un outil) qui reporte tous les `Corrige:` et `Refs:`. |
| **B. Commit de merge** (fusion à deux parents) | Les commits de la branche sont conservés, regroupés par un commit de fusion. | Granularité préservée ; chaque `Corrige:` reste attaché au commit qui l'a corrigé ; la PR reste identifiable comme un bloc. | Historique plus touffu ; les commits de mise à jour de branche (« merge main into … ») le polluent si on ne les évite pas. | **Préservés tels quels.** C'est l'option la plus favorable à la traçabilité finding ↔ correction. |
| **C. Rebase puis avance rapide** (historique linéaire) | Les commits de la branche sont rejoués sur la branche principale, sans commit de fusion. | Historique linéaire et granulaire ; `git bisect` optimal. | Le regroupement par PR disparaît (sauf si le titre de PR est repris ailleurs) ; SHA réécrits (les liens vers les commits relus en PR changent). | **Préservés**, mais les SHA cités dans les fils de revue ne correspondent plus. |

**Recommandation** :

- si vous pratiquez la revue assistée avec findings identifiés et footers `Corrige:` : **B (commit de merge)**, avec mise à jour des branches par **rebase** plutôt que par fusion de la branche principale, pour éviter les commits « merge main into … » ;
- si vous préférez un historique principal minimaliste : **A (squash)**, à condition d'**outiller l'agrégation** des footers dans le message final et de conserver la branche (ou la PR) comme archive des commits intermédiaires ;
- dans tous les cas : **configurer la forge pour n'autoriser qu'une seule stratégie**, et l'écrire dans le skill `git-conventions`. Une doctrine qui suppose le squash alors que la forge fusionne par commit de merge produit des consignes fausses.

---

## 8. Découper le travail

### 8.1 La règle

**Une PR porte un seul sujet, livrable et relisible seul. Un correctif et une nouvelle fonctionnalité = deux PR, sur deux branches.**

Pourquoi : revue plus rapide et ciblée ; retour arrière chirurgical ; changelog net (une intention = une entrée) ; un blocage sur un sujet (revue en attente, CI rouge) ne retient pas l'autre ; contexte d'agent non pollué (P8).

Le découpage se **conseille avant de commencer** : le dire au départ coûte une phrase, le découvrir en ouvrant la PR coûte un re-découpage. C'est pourquoi `feature-implement` et `bug-fix` vérifient le caractère mono-sujet de la demande **avant** de planifier, et `self-review` le revérifie sur le diff final.

### 8.2 Les trois axes

| Axe | Principe | Exemple Atlas |
|---|---|---|
| **Par intention** | La nature prime : `fix/…` d'un côté, `feat/…` de l'autre. | Un bug de la recherche découvert pendant PROJ-123 part sur `fix/PROJ-130-filtre-segment-vide`, avec sa propre PR. |
| **Par dépendance** | Si la fonctionnalité a besoin d'un refactor, le `refactor/…` sort en PR **préalable**, fusionnée d'abord ; la fonctionnalité part ensuite de cette base. À défaut, des PR **empilées** (la seconde cible la première). | Le partage du schéma de formulaire, s'il était volumineux, partirait seul (`refactor/PROJ-125-schema-formulaire-client`), avant l'écran de modification. |
| **Par taille** | Une fonctionnalité trop grosse se tranche par couche ou par critère d'acceptation ; chaque tranche ou groupe de tranches se relit seul. | `feat/PROJ-123-api-modification-client`, puis `feat/PROJ-123-ecran-modification-client`. |

### 8.3 L'exception de l'indissociable

Un changement **réellement indissociable** — le correctif vit dans le code même de la fonctionnalité et n'a aucun sens séparé — reste dans une seule PR. C'est l'exception qui **se justifie en une ligne** dans la section « Contexte » de la PR, pas le défaut.

---

## 9. Outiller les conventions

Une règle non outillée dérive (G5). Nous recommandons de contrôler chaque convention **à deux endroits** : localement (retour immédiat, contournable) et en CI (**non contournable**, P14).

### 9.1 Ce qu'il faut outiller

| Contrôle | Où | Comment |
|---|---|---|
| **Format du message de commit** | Hook *commit-msg* **et** job de CI | Lint de chaque message de la branche : type dans la liste, scope dans la liste fermée, minuscule initiale, pas de point final, en-tête ≤ 72 caractères, footers bien formés (une valeur par ligne). |
| **Nom de branche** | Hook *pre-push* **et** job de CI | Expression régulière sur le nom de la branche source de la PR. |
| **Titre de PR** | Job de CI (ou règle de la forge) | Même lint que l'en-tête de commit. |
| **Lien ticket** | Job de CI | Le titre, la branche ou au moins un commit référence un ticket existant (`Refs:`) ; si un connecteur vers l'outil de ticketing est disponible, vérifier que le ticket existe et n'est pas clos. |
| **Gabarit de PR** | Fichier versionné dans le dépôt | À l'emplacement lu par la forge ; un job peut vérifier la présence des sections obligatoires. |
| **Protection des branches** | Configuration de la forge | Approbation, CI verte, fils résolus, push forcé interdit. Documentée dans le dépôt (section 5.2). |
| **Format et lint du code** | Hook *pre-commit* et CI | Voir [10 — TDD et implémentation par tranches](10-tdd-et-implementation-par-tranches.md), section 11. |

### 9.2 Exemples de règles

En-tête de commit (expression régulière indicative, à adapter à votre liste de types et de scopes) :

```text
^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([a-z0-9-]+\))?!?: [^A-Z].*[^.]$
```

à compléter par une vérification de longueur (≤ 72) et par l'autorisation des messages générés par git lui-même (`Revert "…"`, fusions si votre stratégie en produit).

Nom de branche :

```text
^(feat|fix|hotfix|chore|docs|refactor|perf|test|ci|build)/[A-Z][A-Z0-9]+-[0-9]+(-[a-z0-9]+){2,5}$
^release/[0-9]+\.[0-9]+\.[0-9]+$
```

Footer `Corrige:` (une valeur par ligne) :

```text
^Corrige: (P[0-9]+-)?(BACK|FRONT|TEST|SEC|ARCH|INT|PLAT)-[0-9]+$
```

### 9.3 Les bonnes pratiques d'outillage

- **Même configuration** en local et en CI : un seul fichier de règles, versionné, lu par le hook et par le job.
- Le hook *commit-msg* **refuse** un message non conforme avec un message d'aide qui montre le format attendu et un exemple.
- Le job de CI vérifie **tous les commits de la branche**, pas seulement le dernier : un hook contourné (option « sans vérification ») ne doit rien laisser passer.
- Les **agents** reçoivent la même règle via le skill `git-conventions` : ils proposent des messages conformes du premier coup, et le hook sert de filet.
- Les **exceptions** (branches de dépendances automatiques, commits générés par la forge) sont des motifs explicites dans la configuration, pas des tolérances implicites.

---

## 10. Qui fait quoi entre agents et humains

### 10.1 Le principe : l'agent propose, l'humain commite et pousse

| Geste | Agent | Humain |
|---|---|---|
| Nommer la branche | Propose un nom conforme. | Crée la branche. |
| Découper en commits | `feature-implement` **propose un découpage atomique**, un commit par tranche ; `bug-fix` propose le commit du correctif ; `review-fix` propose le commit d'un fil de revue. | Valide, ajuste. |
| Rédiger les messages | Propose en-tête, corps et footers (`Refs:`, `Corrige:`). | Relit et valide. |
| `git add` / `git commit` | **Non** (P1). | Commite ; le hook *pre-commit* et *commit-msg* s'exécutent. |
| `git push` | **Non** (P1). | Pousse. |
| Ouvrir la PR | **Non** : `self-review` prépare le contenu, mais n'ouvre pas la PR. | Ouvre la PR avec le gabarit. |
| Répondre à un fil de revue | `review-fix` **propose** le texte de réponse. | Publie la réponse. |
| Mettre à jour le ticket | Propose le texte. | Met à jour le ticket. |
| Fusionner | **Jamais.** | Fusionne après approbation et CI verte. |

Les agents peuvent utiliser les commandes git **de lecture** (`git diff`, `git log`, `git status`), sur accord de l'humain (G4).

Deux raisons à ce partage : l'humain reste **responsable** de ce qui entre dans l'historique partagé, et le moment du commit est **celui où il relit** ce que l'agent a produit.

### 10.2 Une délégation encadrée : publier après validation explicite

Certaines équipes souhaitent que l'agent qui traite **un** fil de revue (`review-fix`) enchaîne lui-même commit, push et réponse au fil, une fois le travail validé. C'est une **décision à prendre**.

| Option | Pour | Contre |
|---|---|---|
| **A. L'humain publie toujours** (P1 strict) | Aucun geste irréversible hors de la main humaine ; simple à auditer. | Quelques manipulations répétitives. |
| **B. Publication après validation explicite d'un résumé** | Gain de temps sur des corrections nombreuses et petites. | Risque d'habituation (validation par réflexe) ; nécessite des droits d'écriture pour l'agent. |

**Recommandation** : A par défaut. Si B est retenue, l'encadrer strictement :

1. l'agent produit un **résumé** : correction faite, preuves, message de commit proposé, texte de réponse au fil ;
2. il **ne publie rien** avant une validation **explicite** de ce résumé (« oui, publie » — pas un silence) ;
3. `git add` **ciblé** sur les fichiers du correctif, jamais `git add -A` si d'autres travaux sont en cours ;
4. message de commit et réponse **identiques** à ce qui a été validé ;
5. jamais de fusion, jamais de push forcé ;
6. la délégation est inscrite dans la consigne de l'agent et dans la charte d'usage de l'équipe.

---

## 11. La chaîne de traçabilité

L'objectif : partir de **n'importe quel maillon** et remonter (ou descendre) toute la chaîne.

```mermaid
flowchart LR
    TICKET["Ticket<br/>PROJ-123"]:::core
    BR["Branche<br/>feat/PROJ-123-…"]:::actor
    CM["Commits<br/>type(scope): …<br/>Refs: PROJ-123"]:::actor
    PR["PR n° 42<br/>titre conventionnel<br/>+ gabarit"]:::store
    REV{"Revue<br/>findings P1-BACK-2…"}:::decision
    FIX["Commits correctifs<br/>Corrige: P1-BACK-2"]:::actor
    MERGE["Fusion sur main<br/>approbation + CI verte"]:::store
    REL["Version 1.4.0<br/>changelog généré"]:::tech
    DEP["Déploiement<br/>par l'outil GitOps"]:::tech

    TICKET --> BR
    BR --> CM
    CM --> PR
    PR --> REV
    REV -->|"findings à corriger"| FIX
    FIX --> REV
    REV -->|"approuvée"| MERGE
    MERGE --> REL
    REL --> DEP

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : bleu = point de départ (ticket) ; jaune = gestes humains (branche, commits, corrections) ; vert = publications dans la forge (PR, fusion) ; rouge = décision de revue ; violet = étapes automatisées (version, déploiement).

Ce que chaque maillon porte, et comment on le retrouve :

| Maillon | Porte | Question à laquelle il répond | Recherche typique |
|---|---|---|---|
| Ticket | Besoin, CA | Pourquoi ce changement ? | — |
| Branche | Référence du ticket | Où se fait le travail ? | lister les branches contenant `PROJ-123` |
| Commits | `Refs:`, corps (pourquoi) | Quel changement pour quel ticket ? | `git log --grep="Refs: PROJ-123"` |
| PR | Titre, gabarit, table CA → tests | Qu'a-t-on livré et prouvé ? | recherche de `PROJ-123` dans la forge |
| Findings | Identifiants `DIM-n` | Qu'a relevé la revue ? | rapport de revue (`docs/reviews/`) |
| Commits correctifs | `Corrige:` | Quel finding est fermé, par quoi ? | `git log --grep="Corrige: P1-BACK-2"` |
| Version | Changelog généré depuis les types | Quand est-ce sorti ? | tag SemVer, notes de version |
| Déploiement | Version appliquée par l'outil GitOps (G3) | Où cela tourne-t-il ? | historique du dépôt de déploiement |
| Tests | Ticket et CA cités dans le code de test | Qu'est-ce qui garantit ce CA ? | recherche de `CA-123-05` dans le dépôt |

---

## 12. Le mode dégradé

Si le push, la création de PR ou l'accès à un connecteur est impossible (permission refusée, connecteur absent, réseau coupé), l'agent **n'échoue pas en silence** (P15). Il :

1. **prépare localement** ce qui peut l'être, au bon format : nom de branche, découpage en commits, messages, description de PR dans un fichier temporaire ;
2. **liste les étapes manuelles exactes** à exécuter par l'humain ;
3. **déclare** clairement qu'il est en mode dégradé, et pourquoi.

Exemple de sortie :

```text
Mode dégradé : le connecteur vers la forge n'est pas disponible.
Préparé localement : branche feat/PROJ-123-modification-client, 8 commits proposés
(messages ci-dessus), description de PR dans docs/reviews/pr-PROJ-123-brouillon.md.

Étapes manuelles :
1. git push -u origin feat/PROJ-123-modification-client
2. Ouvrir la PR vers main avec le titre :
   feat(clients): permet la modification des coordonnées d'un client
3. Coller la description depuis le fichier de brouillon.
```

---

## 13. Pièges fréquents

| Piège | Symptôme | Remède |
|---|---|---|
| **Convention annoncée, jamais outillée** | La doctrine cite un lint de commits et un gabarit de PR qui n'existent pas dans le dépôt ; la norme dérive en quelques semaines. | Outiller (section 9) **avant** d'annoncer ; vérifier la présence des fichiers lors de l'audit du dépôt. |
| **Ticket en suffixe d'en-tête** (`… (PROJ-123)`) | Visible dans l'historique condensé, mais consomme une dizaine de caractères : la majorité des en-têtes dépassent 72 caractères. | Décider (section 14) : footer seul, ou suffixe toléré avec une limite relevée — mais pas les deux règles contradictoires à la fois. |
| **Plusieurs findings sur une ligne `Corrige:`** | Un outil qui lit les footers ligne à ligne ne voit qu'une valeur. | Une ligne par finding ; le lint du footer le rejette. |
| **Doctrine et forge en désaccord sur la fusion** | Le skill suppose le squash, la forge fusionne par commit de merge (ou l'inverse). | Choisir une stratégie (section 7), la configurer comme **seule** option autorisée, l'écrire dans le skill. |
| **Commits de mise à jour de branche** | Historique pollué de « merge main into … » au message par défaut. | Mettre à jour par rebase avant publication ; si une fusion est nécessaire, message conventionnel. |
| **CI hébergée hors de la forge** | Le statut de CI ne remonte pas dans la PR ; « CI verte » se vérifie ailleurs, donc s'oublie. | Faire remonter le statut dans la PR et le rendre obligatoire pour la fusion. |
| **Règles de protection invisibles** | Les agents et les nouveaux arrivants ignorent le nombre d'approbations ou les contrôles obligatoires. | Les documenter dans le fichier d'instructions du dépôt (G2). |
| **Identifiants de findings ambigus** | `BACK-1` désigne trois findings différents sur une PR revue trois fois. | Préfixe de passe `P2-BACK-1`. |

---

## 14. Adapter à votre contexte

**Décisions à prendre** (à écrire dans le skill `git-conventions`, puis à outiller) :

| Décision | Options | Recommandation |
|---|---|---|
| **Langue des messages** | Langue de l'équipe · anglais | La langue des tickets et des specs (section 3.2). |
| **Place du ticket dans le message** | A) footer `Refs:` seul · B) suffixe d'en-tête + footer · C) suffixe seul | A : l'en-tête reste court, le lien est lisible par les outils. Si l'équipe tient au ticket visible dans l'historique condensé, B avec une limite d'en-tête relevée et écrite — jamais C. |
| **Liste des scopes** | Ouverte · fermée | Fermée (modules et briques du dépôt), versionnée avec la configuration du lint. |
| **Stratégie de fusion** | Squash · commit de merge · rebase | Section 7 : commit de merge si vous tracez les findings. |
| **Modèle de branches** | Tronc + branches courtes · branche d'intégration | Tronc + branches courtes pour la plupart des équipes ; branche d'intégration si les livraisons sont planifiées par lots. |
| **Nombre d'approbations** | 1 · 2 · 1 + propriétaire du code | 1 minimum ; 2 ou un propriétaire désigné pour les zones sensibles (sécurité, facturation, migrations). |
| **Délégation de publication à un agent** | Jamais · après validation explicite | Jamais par défaut (section 10.2). |
| **Commits signés** | Non · obligatoires | Obligatoires dans les contextes réglementés ou si l'intégrité de la chaîne est auditée. |

**Points de variation** :

- **Plusieurs dépôts** (front et back séparés) : même norme dans chaque dépôt, même référence de ticket ; la PR du consommateur cite la PR du fournisseur du contrat.
- **Monodépôt** : la liste des scopes devient essentielle (elle sert aussi à filtrer le changelog par composant).
- **Pas d'outil de ticketing** : utiliser les tickets de la forge ; le format `PROJ-123` devient le format natif de vos tickets, la règle de branche s'adapte.
- **Logiciel distribué à des tiers** : `BREAKING CHANGE:` et le changelog généré deviennent contractuels ; ajoutez un contrôle en CI qui exige une section de migration dans la PR quand une rupture est déclarée.

---

## 15. Pour aller plus loin

**Dans ce guide**

- [01 — Vision et principes](01-vision-et-principes.md) — P1 (gestes irréversibles), P8 (un sujet à la fois), P14 (CI), G5 (outiller).
- [02 — Lexique](02-lexique.md) — Conventional Commits, footer, finding, squash, rebase, PR…
- [06 — Cycle de vie d'un ticket avec l'IA](06-cycle-de-vie-d-un-ticket-avec-l-ia.md) — le parcours complet du ticket à la fusion.
- [07 — Guide pratique du développeur](07-guide-pratique-du-developpeur.md) — les gestes au quotidien.
- [09 — Revue de code assistée](09-revue-de-code-assistee.md) — findings `DIM-n`, lots, `Corrige:`, re-revue.
- [10 — TDD et implémentation par tranches](10-tdd-et-implementation-par-tranches.md) — un commit par tranche, hook pre-commit.
- [13 — Connecteurs et intégrations](13-connecteurs-et-integrations.md) — connecteurs (MCP) vers la forge et l'outil de ticketing.
- [15 — Mise en place technique](15-mise-en-place-technique.md) — installer les hooks et les jobs de lint.
- [16 — FAQ et dépannage](16-faq-et-depannage.md) — hook bloquant, push refusé.
- [21 — Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md) — faire évoluer le skill `git-conventions`.

**Modèles**

- [Description de PR](modeles/modele-description-pr.md)
- [Plan de tranches](modeles/modele-plan-de-tranches.md)
- [Réponse à un fil de revue](modeles/modele-reponse-fil-de-revue.md)
- [Post de lot](modeles/modele-post-de-lot.md)

**Références externes**

- Spécification Conventional Commits (conventionalcommits.org).
- Spécification SemVer (semver.org).
