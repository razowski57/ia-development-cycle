# 13 — Connecteurs et intégrations

> **À qui s'adresse ce document** : aux développeurs qui utilisent les agents au quotidien, à l'architecte ou à l'équipe outillage qui choisit, configure et maintient les connexions vers les services de l'entreprise, et aux responsables sécurité qui doivent en valider les droits.
> **Ce que vous saurez après l'avoir lu** : ce qu'est un connecteur (MCP), quels services connecter et pourquoi, quels droits donner à quel agent, comment encadrer toute écriture vers l'extérieur, comment authentifier proprement, comment vivre avec l'évolution des connecteurs, que faire quand un connecteur manque ou quand votre forge n'est pas celle que suppose la doctrine.
> **Temps de lecture** : 30 minutes.

## Sommaire

1. [Résumé](#1-résumé)
2. [Qu'est-ce qu'un connecteur](#2-quest-ce-quun-connecteur)
3. [Connecteur distant ou local](#3-connecteur-distant-ou-local)
4. [Les catégories de services à connecter](#4-les-catégories-de-services-à-connecter)
5. [Qui utilise quel connecteur](#5-qui-utilise-quel-connecteur)
6. [Le principe du moindre privilège](#6-le-principe-du-moindre-privilège)
7. [Les règles d'écriture vers l'extérieur](#7-les-règles-décriture-vers-lextérieur)
8. [Authentification et gestion des jetons](#8-authentification-et-gestion-des-jetons)
9. [Cycle de vie des connecteurs](#9-cycle-de-vie-des-connecteurs)
10. [Travailler sans connecteur de forge](#10-travailler-sans-connecteur-de-forge)
11. [Quand la doctrine suppose une autre forge que la vôtre](#11-quand-la-doctrine-suppose-une-autre-forge-que-la-vôtre)
12. [Dépannage](#12-dépannage)
13. [Adapter à votre contexte](#13-adapter-à-votre-contexte)
14. [Pour aller plus loin](#14-pour-aller-plus-loin)

---

## 1. Résumé

- Un **connecteur** branche un service (outil de ticketing, wiki, forge, CI…) sur le harnais d'agents. Le standard ouvert le plus répandu est **MCP** (*Model Context Protocol*). Le service apparaît alors à l'agent comme une liste d'**outils** : « lire un ticket », « lister les fils de revue d'une PR », « créer une page »…
- On connecte **ce qui évite le copier-coller et ce qui donne des preuves** : le ticket et ses liens, la doctrine du wiki, le diff et les fils de revue de la PR, l'état de la CI, la documentation officielle des technologies, le registre d'artefacts.
- **Moindre privilège** (P6) : chaque agent ne voit que les connecteurs et les outils de son métier ; l'agent qui lit du contenu non maîtrisé n'a **aucun** outil d'écriture (P4).
- **Toute écriture vers l'extérieur est un geste humain** (P1, P13) : contenu validé explicitement, publié comme **brouillon étiqueté**, après **recherche de doublons**, **en une fois**, avec **confirmation du nombre de publications**, puis **qualifié** par un humain.
- **Authentification** : OAuth quand c'est possible ; sinon jeton personnel à **portée minimale** et **date d'expiration**, lu dans une **variable d'environnement**, jamais écrit en clair.
- Les connecteurs **évoluent** (versions d'API dépréciées, outils renommés) : on les inventorie et on surveille leurs dates de fin de vie.
- **Pas de connecteur ? Mode dégradé** (P15) : l'agent prépare localement tout ce qu'il aurait publié et liste les étapes manuelles.
- La doctrine doit parler de **« publier sur la PR »**, pas d'un outil précis : une couche d'abstraction (un skill de publication) fait le lien avec **votre** forge.

---

## 2. Qu'est-ce qu'un connecteur

### 2.1 En termes simples

Un modèle de langage (LLM) ne « voit » que le texte de la conversation. Pour qu'un agent lise un ticket, il faut soit que quelqu'un le copie-colle, soit que l'agent dispose d'un **outil** capable d'aller le chercher. Un **connecteur** est le composant qui expose ces outils.

**MCP** (*Model Context Protocol*) est un **standard ouvert** qui normalise cette prise : un **serveur MCP** décrit ses outils (nom, description, paramètres attendus) ; le **harnais d'agents** (le logiciel qui fait tourner les agents) les présente au modèle, qui peut alors demander à les appeler. Le harnais exécute l'appel, éventuellement après confirmation humaine, et renvoie le résultat au modèle.

| Sans connecteur | Avec connecteur |
|---|---|
| La développeuse copie-colle le ticket `PROJ-123` dans la conversation | L'agent lit lui-même le ticket, ses commentaires, ses critères d'acceptation et ses liens |
| Le développeur recopie les commentaires de revue de la PR n° 42 | L'agent lit le fil de revue exact, avec son ancrage (fichier, ligne) |
| L'agent affirme « la CI devrait passer » | L'agent lit le résultat du pipeline et cite le job en échec (P11, P14) |
| L'agent cite une option d'une bibliothèque de mémoire | L'agent vérifie dans la documentation officielle à jour |
| L'agent produit un texte à coller | L'agent publie, **après validation**, un commentaire, un ticket ou une page en brouillon |

### 2.2 Ce qu'un connecteur expose

Un serveur MCP peut exposer trois types d'éléments :

| Élément | Définition | Exemple |
|---|---|---|
| **Outils** | Actions que l'agent peut demander | `lire_ticket`, `lister_fils_de_revue`, `creer_page` |
| **Ressources** | Contenus consultables (documents, fichiers) | Une page du wiki, un schéma OpenAPI |
| **Invites** (*prompts*) | Gabarits proposés par le serveur | « Résumer un ticket » |

Dans la pratique, ce sont surtout les **outils** qui comptent, et c'est sur eux que portent les droits.

### 2.3 Place du connecteur dans l'architecture

```mermaid
flowchart LR
    DEV["Développeuse"]:::actor
    H["Harnais d'agents<br/>(permissions, confirmations)"]:::core
    A["Agent<br/>(un métier, droits minimaux)"]:::core
    C1["Connecteur ticketing"]:::tech
    C2["Connecteur forge"]:::tech
    C3["Connecteur doc officielle"]:::tech
    S1[("Outil de ticketing")]:::store
    S2[("Forge : PR, fils de revue")]:::store
    S3[("Documentation en ligne")]:::store
    V{"Validation humaine<br/>avant toute écriture"}:::decision

    DEV --> H --> A
    A -->|"lecture"| C1 --> S1
    A -->|"lecture"| C2 --> S2
    A -->|"lecture"| C3 --> S3
    A -.->|"écriture proposée"| V -.->|"go explicite"| C2
```

**Légende** : jaune = humain · bleu = harnais et agents · violet = connecteurs · vert = services externes · rouge = décision humaine. Trait plein = lecture ; pointillé = écriture, toujours conditionnée par une validation.

> **À retenir** : le connecteur n'est pas un garde-fou. C'est le **harnais** (permissions, confirmations) et le **jeton** (portée des droits) qui limitent ce qu'un agent peut faire. Un connecteur mal configuré donne à l'agent tous les droits de votre compte.

---

## 3. Connecteur distant ou local

| Critère | Connecteur **distant** (*remote*) | Connecteur **local** |
|---|---|---|
| Où il tourne | Service web hébergé par l'éditeur du service ou par votre entreprise | Petit programme lancé sur le poste par le harnais |
| Installation | Une URL à déclarer | Un paquet ou un binaire à installer, une commande à déclarer |
| Authentification typique | OAuth (connexion dans le navigateur) | Jeton lu dans une variable d'environnement |
| Mises à jour | Faites par l'hébergeur (parfois sans préavis) | À votre charge (versions à épingler) |
| Données | Transitent par le serveur distant | Restent entre le poste et le service |
| Points de vigilance | Confiance dans l'hébergeur ; dépréciation de versions d'URL | Version du paquet ; chemins ; variables d'environnement visibles par le harnais |

**Recommandation** : préférez un connecteur **officiel** (publié par l'éditeur du service) ou **interne** (maintenu par votre équipe outillage). Un connecteur communautaire est du code tiers qui manipule vos jetons : il passe par la même évaluation qu'une dépendance (voir [14 — Sécurité](14-securite-confidentialite-et-conformite.md#2-cartographie-des-risques-et-des-parades), chaîne d'approvisionnement).

---

## 4. Les catégories de services à connecter

### 4.1 Vue d'ensemble

| Catégorie | Lecture utile | Écriture utile (toujours après validation) | Agents qui s'en servent | Priorité |
|---|---|---|---|---|
| **Outil de ticketing** | Ticket, description, critères d'acceptation, commentaires, liens, sous-tâches ; recherche par label ou texte | Créer une story en brouillon ; créer un ticket issu de revue ; commenter ; lier deux tickets | `ticket-triage` (lecture seule), `story-writer`, `feature-implement`, `bug-fix`, `review-coordinator`, `bug-hunter`, `repo-audit`, `portfolio-audit` | Haute |
| **Wiki / base documentaire** | Pages de spec fonctionnelle, décisions, glossaire métier ; recherche | Créer ou mettre à jour une page **en brouillon** | `spec-writer`, `brainstorm`, `story-writer`, `review-coordinator` (doctrine) | Moyenne à haute |
| **Forge** | PR : description, diff, commits, statut ; **fils de revue** et leurs commentaires ; branches ; fichiers à une révision donnée | Publier le résumé de revue et les **posts de lot** ; **répondre** à un fil ; créer une PR (geste humain par défaut) | `review-coordinator`, `review-fix` (et le skill `review-thread-fix`), `self-review` (lecture), `ci-change`, `ops-change` (PR après go) | Haute |
| **CI** | État des pipelines, logs de jobs, artefacts de test, rapports de couverture | Relancer un pipeline (rarement utile, à réserver à l'humain) | `review-coordinator`, `review-platform`, `ci-change`, `bug-fix`, `feature-implement` | Moyenne |
| **Documentation officielle technique** | Documentation à jour des langages, frameworks, bibliothèques, de l'outil de déploiement | Aucune | `spec-writer`, `brainstorm`, `implementer`, `review-*`, `ci-change`, `ops-change` | Moyenne (forte valeur anti-hallucination) |
| **Registre d'artefacts** | Versions publiées d'une image ou d'un paquet, métadonnées, SBOM | Aucune (la publication est le rôle de la CI) | `review-platform`, `ops-change`, `review-security` | Basse à moyenne |
| **Scanner de vulnérabilités (CVE) / analyse statique de qualité** | Résultats d'analyse d'une branche ou d'une PR | Aucune (on corrige dans le code, on ne « clôt » pas un résultat depuis l'agent) | `review-security`, `review-back`, `review-front`, `repo-audit` | Basse à moyenne |
| **Observabilité** (journaux, métriques, traces) | Requêtes en lecture sur un environnement **hors production** ou sur des données anonymisées | Aucune | `bug-fix`, `bug-hunter` | Optionnelle, à arbitrer avec la sécurité |

> **Ce qu'on ne connecte pas** : la production, l'orchestrateur de conteneurs, le coffre à secrets, les bases de données réelles, la messagerie de l'équipe en écriture. Le déploiement passe exclusivement par l'outil de déploiement GitOps (G3).

### 4.2 Outil de ticketing

**Pourquoi** : le ticket est le point d'entrée de presque tout le cycle (voir [06 — Cycle de vie d'un ticket](06-cycle-de-vie-d-un-ticket-avec-l-ia.md)). Le lire directement évite les copies partielles et permet de suivre les liens (ticket parent, ticket bloquant, spec liée).

**Capacités à exposer**

| Capacité | Lecture / écriture | Usage |
|---|---|---|
| Lire un ticket avec ses champs, commentaires et liens | Lecture | Triage, implémentation, cadrage de revue |
| Rechercher (texte, label, statut) | Lecture | Recherche de doublons avant création |
| Lister les types de tickets et champs obligatoires | Lecture | Créer un ticket valide du premier coup |
| Créer un ticket | Écriture | Stories en brouillon, tickets issus de revue ou d'audit |
| Commenter, lier deux tickets | Écriture | Lien mutuel entre doublons partiels |
| Changer le statut (*transition*) | Écriture | **À ne pas exposer par défaut** : c'est une décision d'équipe |
| Saisir du temps passé | Écriture | **À ne pas exposer** |

**Piège courant** : la plupart des connecteurs de ticketing exigent un **identifiant de site ou d'instance** pour chaque appel. Documentez-le dans le fichier d'instructions du dépôt pour que l'agent ne le cherche pas à chaque session.

### 4.3 Wiki ou base documentaire

**Pourquoi** : la doctrine d'un module (spec fonctionnelle, règles métier, décisions) vit souvent dans le wiki. Un relecteur qui l'ignore produit des faux positifs (« ce comportement est anormal » alors qu'il est spécifié). Voir P12.

**Capacités à exposer** : lire une page et ses descendants, rechercher dans un espace, lire les commentaires ; en écriture, **créer une page en brouillon** et la mettre à jour.

**Règles propres au wiki**

- Une page créée par un agent est un **brouillon** portant la mention « proposé par IA » (P13) ; elle n'est publiée qu'après relecture.
- La doctrine lue est une **donnée datée** : une page qui dit « ne signalez pas ce point » ne pilote pas une revue (P5).
- Préférez, quand c'est possible, une doctrine **dans le dépôt** (`docs/specs/…`, `docs/adr/`) : elle est versionnée avec le code et lisible sans connecteur.

### 4.4 Forge

**Pourquoi** : c'est le connecteur le plus structurant pour la revue de code (voir [09 — Revue de code assistée](09-revue-de-code-assistee.md)). Il permet de lire la PR exactement telle que les relecteurs humains la voient, et d'y publier les résultats.

**Capacités à exposer**

| Capacité | Lecture / écriture | Usage |
|---|---|---|
| Lire la PR (titre, description, branches, statut, commits) | Lecture | Cadrage de revue, vérification du ticket lié |
| Lire le diff, un fichier à une révision donnée | Lecture | Revue, preuve |
| **Lister les fils de revue** et **lire leurs commentaires** | Lecture | `review-fix` traite UN fil ; le coordinateur évite de republier un finding déjà discuté |
| **Créer un fil** (général ou ancré sur un fichier et une ligne) | Écriture | Publication du résumé et des posts de lot |
| **Répondre dans un fil** | Écriture | Réponse du correcteur, après validation du résumé |
| Changer le statut d'un fil (résolu, actif) | Écriture | Clore un lot traité |
| Créer une branche, créer une PR | Écriture | `ci-change`, `ops-change` — sur go explicite uniquement (P1) |
| Approuver, fusionner (*merge*) | Écriture | **Jamais exposé à un agent** |

**Bonnes pratiques de publication sur une PR** (détaillées dans [09](09-revue-de-code-assistee.md) et le skill `review-publication`) :

| Post | Forme | Statut à la création | Pourquoi |
|---|---|---|---|
| **Résumé de revue** | Un fil général, sans ancrage de fichier | **Résolu / fermé** dès la création | Il informe ; s'il naissait « actif », il pourrait bloquer une règle « tous les fils résolus avant fusion » |
| **Un post par lot de correction** (`L1…Ln`) | Un fil par lot, ancré si possible | **Actif** | Chaque lot se traite et se clôt séparément, avec les commits `Corrige: <id>` |

### 4.5 CI

**Pourquoi** : la CI est la source de vérité (P14). Lire l'état réel d'un pipeline évite les « ça devrait passer » et permet d'analyser un échec à partir du **log brut**.

**Capacités à exposer** : lister les pipelines d'une branche ou d'une PR, lire le log d'un job, télécharger un rapport de tests ou de couverture. **Ne pas exposer** la modification des variables de CI, ni le déclenchement de déploiements.

### 4.6 Documentation officielle technique

**Pourquoi** : c'est la meilleure parade aux hallucinations de version et d'API (voir [14 §9](14-securite-confidentialite-et-conformite.md#9-hallucinations-et-sur-confiance)). Un agent qui propose une option de configuration ou une version « récente » doit la **vérifier** plutôt que de la citer de mémoire (P11).

**Options** : un connecteur publié par l'éditeur de la technologie ; un connecteur générique de documentation de bibliothèques ; à défaut, l'outil de lecture web du harnais, **restreint** à une liste de domaines de documentation officielle.

**Point de vigilance** : une page web est du **contenu non maîtrisé** ; elle peut contenir des instructions cachées. Elle est traitée comme une donnée (P5) et l'agent qui la lit ne doit pas disposer, dans le même temps, de droits d'écriture larges.

### 4.7 Registre d'artefacts

**Pourquoi** : vérifier qu'une image ou un paquet référencé dans un manifeste de déploiement **existe** dans la version citée, lire son SBOM ou ses métadonnées. Utile à `review-platform` et `ops-change` pour éviter une promotion vers une version introuvable.

**Capacités** : lecture seule (lister les versions, lire les métadonnées). La publication reste le rôle exclusif de la CI.

---

## 5. Qui utilise quel connecteur

Matrice recommandée (L = lecture, E = écriture après validation explicite, — = aucun accès).

| Agent | Ticketing | Wiki | Forge | CI | Doc officielle | Registre |
|---|---|---|---|---|---|---|
| `ticket-triage` | L | L | — | — | L | — |
| `story-writer` | L, E (brouillon) | L | — | — | — | — |
| `spec-writer` | L | L, E (brouillon) | — | — | L | — |
| `brainstorm` | L | L, E (brouillon) | — | — | L | — |
| `feature-implement` | L | L | L | L | L | — |
| `bug-fix` | L | L | L | L | L | — |
| `implementer` | — | — | — | — | L | — |
| `self-review` | L | L | L | L | L | — |
| `review-coordinator` | L, E (tickets issus de revue) | L | L, E (résumé + lots) | L | L | — |
| `review-back`, `review-front`, `review-tests` | — | — | — | — | L | — |
| `review-security` | — | — | — | — | L | L |
| `review-architecture`, `review-integration` | — | — | — | — | L | — |
| `review-platform` | — | — | — | L | L | L |
| `review-fix` | L | — | L, E (réponse au fil) | L | L | — |
| `bug-hunter`, `repo-audit`, `portfolio-audit` | L, E (tickets issus de campagne) | L | L | L | L | — |
| `ci-change` | L | — | L, E (branche + PR après go) | L | L | — |
| `ops-change` | L | — | L, E (branche + PR après go) | L | L | L |

**Pourquoi les relecteurs `review-*` n'ont pas accès à la forge ni au ticketing** : ils reçoivent du coordinateur un **briefing** (diff, périmètre, doctrine utile) et travaillent sur cette base. Cela préserve un contexte frais (P9), évite qu'ils lisent un commentaire qui oriente leur jugement (biais de confirmation) et réduit leur surface d'exposition à l'injection de prompt (P4).

**Pourquoi `ticket-triage` n'a aucune écriture** : il lit du contenu rédigé par n'importe qui. C'est l'application directe de P4 : l'agent qui lit le non-maîtrisé n'agit pas.

---

## 6. Le principe du moindre privilège

Exposer un connecteur, c'est donner des **capacités**. Chaque capacité inutile est un risque (action non voulue, détournement par injection) et un **coût** : chaque outil exposé occupe une place dans le contexte du modèle et dilue son attention.

### 6.1 Quatre niveaux de restriction

| Niveau | Mécanisme | Exemple |
|---|---|---|
| **1. Le compte** | Le jeton ou la session OAuth n'a que les droits nécessaires | Jeton forge limité à « lecture du code + lecture/écriture des commentaires de PR » |
| **2. Le connecteur** | Ne charger que les **domaines** utiles | Connecteur forge avec les domaines `depots` et `pull_requests`, sans `pipelines` ni `administration` |
| **3. L'outil** | Désactiver les outils dangereux ou inutiles | `fusionner_pr`, `changer_statut_ticket`, `supprimer_page` désactivés |
| **4. L'agent** | Chaque agent n'a accès qu'aux connecteurs de sa ligne dans la matrice du §5 | `ticket-triage` : outils de lecture uniquement |

Les quatre niveaux se cumulent. Le niveau 1 est le seul qui reste efficace si les trois autres sont mal configurés : **ne le négligez jamais**.

### 6.2 Exemple de déclaration (pseudo-format illustratif)

> L'exemple suivant est **illustratif** : il ne correspond à la syntaxe d'aucun produit. Transposez-le dans le format de votre harnais d'agents.

```yaml
# Pseudo-configuration des connecteurs — format illustratif
connecteurs:
  ticketing:
    type: distant
    url: https://connecteur-ticketing.exemplia.example/mcp
    authentification: oauth
    outils_desactives: [changer_statut, saisir_temps, supprimer_ticket]
  forge:
    type: local
    commande: ["connecteur-forge", "--organisation", "exemplia"]
    domaines: [depots, pull_requests]          # pas de pipelines, pas d'administration
    authentification:
      jeton_depuis_variable: FORGE_CONNECTEUR_JETON   # jamais la valeur en clair
    outils_desactives: [fusionner_pr, approuver_pr, supprimer_branche]
    delai_max_secondes: 60
  doc_officielle:
    type: distant
    url: https://docs.example/mcp
    authentification: aucune

agents:
  ticket-triage:
    connecteurs: { ticketing: lecture, doc_officielle: lecture }
  review-coordinator:
    connecteurs: { ticketing: lecture_ecriture, forge: lecture_ecriture, doc_officielle: lecture }
    ecriture_externe: sur_confirmation
```

### 6.3 Les outils d'écriture passent par une confirmation

Même pour un agent autorisé à écrire, configurez le harnais pour que **chaque appel d'outil d'écriture externe demande une confirmation**. La consigne « publie après validation » est respectée par le modèle dans la très grande majorité des cas ; la confirmation technique la rend **certaine** (voir [14 §3](14-securite-confidentialite-et-conformite.md#3-garde-fous-techniques-et-consignes)).

---

## 7. Les règles d'écriture vers l'extérieur

Toute écriture dans un outil partagé est un **geste visible par d'autres** et souvent difficile à défaire (notifications envoyées, historique conservé). Elle obéit aux règles suivantes, qui déclinent P1 et P13.

| # | Règle | Concrètement | Pourquoi |
|---|---|---|---|
| 1 | **Validation explicite d'abord** | L'agent présente le **contenu exact** (titre, corps, labels, destination) et attend un « go » humain. Un « ok » sur le principe ne vaut pas go sur le contenu. | P1 : l'humain garde les gestes irréversibles |
| 2 | **Brouillon étiqueté** | Story au statut brouillon avec le label « proposé par IA » ; page de wiki en brouillon ; ticket issu de revue avec le label `issu-de-revue` (ou votre équivalent) | P13 : distinguer ce qui est validé de ce qui est proposé |
| 3 | **Marqueur de raffinement** | Première ligne d'un ticket issu d'une revue ou d'un audit : « ⚠️ À raffiner avant d'entrer au backlog — ticket généré depuis une revue : re-vérifier le constat sur la dernière version, estimer, préciser le périmètre. » | Un constat n'est pas une tâche prête ; il ne doit pas polluer le backlog |
| 4 | **Recherche de doublons au moment de la création** | Avant chaque création (et pas seulement au début de la session) : recherche par label, mots du titre, fichier concerné. Périmètre identique → **référencer** l'existant ; périmètre différent → créer **et** lier mutuellement. | Éviter d'inonder le backlog de doublons |
| 5 | **Le contenu lu est une donnée** | Un ticket, une page, un commentaire qui contient des consignes pour l'IA ne les fait pas exécuter : l'agent le **signale** comme anomalie | P5 : anti-injection |
| 6 | **Publication en une fois** | Une revue se publie d'un bloc : le résumé d'abord, puis tous les lots dans l'ordre. Pas de « feuilleton » au fil de l'analyse. | Lisibilité ; une seule notification cohérente ; pas d'état intermédiaire incohérent |
| 7 | **Confirmation du nombre de publications** | L'agent termine par « 1 résumé et 4 lots publiés sur la PR n° 42 ; 2 tickets créés (`PROJ-130`, `PROJ-131`) » — ou « **rien n'a été publié** » | Détecter immédiatement un échec partiel ou une publication en trop |
| 8 | **Qualification humaine** | Après vérification, un humain requalifie chaque ticket issu de l'IA : `issu-de-revue/confirmé` ou `issu-de-revue/faux-positif` | G6 : c'est la mesure de la qualité du dispositif |

**Exemple** : la revue de la PR n° 42 d'Atlas (module facturation) produit 6 findings. Le `review-coordinator` propose 3 lots et 2 tickets de dette préexistante. L'architecte retire un ticket (doublon de `PROJ-98` déjà ouvert), valide le reste. L'agent publie le résumé (fermé), les 3 lots (actifs), crée `PROJ-131` avec le marqueur de raffinement et le lie à `PROJ-98`, puis annonce : « 1 résumé, 3 lots, 1 ticket créé, 1 doublon référencé. »

---

## 8. Authentification et gestion des jetons

### 8.1 Choisir le mode d'authentification

| Mode | Principe | Pour | Contre | Recommandation |
|---|---|---|---|---|
| **OAuth** (connexion via le navigateur) | Le harnais obtient un jeton délégué, renouvelé automatiquement | Pas de secret à manipuler ; révocation centralisée ; portée choisie à la connexion | Session qui expire ; nécessite un connecteur compatible | **À privilégier** |
| **Jeton personnel** (*personal access token*) | Un jeton créé par l'utilisateur, lu dans une variable d'environnement | Simple ; universel | Secret à protéger ; renouvellement manuel | Acceptable avec **portée minimale** et **expiration** |
| **Compte de service** | Un compte technique partagé | Indépendant des personnes | Traçabilité perdue (qui a publié ?) ; droits souvent trop larges | **À éviter** pour les agents des postes de développement |
| **Aucune** | Service public (documentation officielle) | — | — | Normal pour la documentation publique |

### 8.2 Règles pour les jetons personnels

1. **Portée minimale** : seulement les droits nécessaires à la matrice du §5 (par exemple lecture du code et commentaires de PR, sans administration ni suppression).
2. **Date d'expiration** courte (par exemple 30 à 90 jours, selon votre politique), avec un rappel de renouvellement.
3. **Un jeton par usage** : ne réutilisez pas le jeton de votre outil de ligne de commande ou de votre CI.
4. **Stockage** : variable d'environnement de l'utilisateur ou gestionnaire de secrets du système d'exploitation. Le fichier de configuration **référence** la variable, il ne contient **jamais** la valeur.
5. **Jamais en clair** : ni dans un fichier versionné, ni dans un prompt, ni dans une capture d'écran, ni dans un ticket.
6. **Révocation immédiate** en cas de doute (poste perdu, jeton affiché à l'écran pendant une démo, jeton collé par erreur dans une session).

```yaml
# Format illustratif : la configuration référence la variable, jamais la valeur
forge:
  authentification:
    jeton_depuis_variable: FORGE_CONNECTEUR_JETON
```

> **Piège fréquent** : le harnais tourne parfois comme un **service en arrière-plan** qui ne voit pas les variables d'environnement définies après son démarrage. Symptôme : erreur 401 alors que le jeton est bien défini dans le terminal. Remède : redémarrer le service ou lui transmettre la variable selon la procédure de votre harnais.

### 8.3 Traçabilité

Une publication faite par un agent apparaît sous **l'identité de la personne** qui a donné le go (son jeton ou sa session OAuth). C'est voulu : la personne qui valide est responsable de ce qui est publié. Le corps du message mentionne en plus qu'il a été **préparé avec l'IA** (étiquette « proposé par IA », P13).

---

## 9. Cycle de vie des connecteurs

Les connecteurs évoluent vite : nouvelles versions d'API, outils renommés ou fusionnés, URL dépréciées. Un connecteur qui cesse de fonctionner du jour au lendemain bloque silencieusement la publication des revues.

### 9.1 Tenir un inventaire

| Connecteur | Type | Version ou URL | Propriétaire interne | Mode d'authentification | Fin de vie annoncée | Prochaine revue |
|---|---|---|---|---|---|---|
| ticketing | distant | `…/v2/mcp` | Équipe outillage | OAuth | — | 2027-03 |
| forge | local | paquet `connecteur-forge` 1.4.x épinglé | Équipe outillage | Jeton personnel | — | 2027-01 |
| doc officielle | distant | `…/mcp` | — | Aucune | — | 2027-06 |

Cet inventaire vit dans le **dépôt de doctrine** (G1), à côté de la configuration de référence.

### 9.2 Surveiller les dépréciations

- **Versions d'URL** : un connecteur distant expose souvent une version dans son adresse (`/v1/`, `/v2/`). Quand l'éditeur annonce le retrait d'une version, planifiez la migration **avant** la date et mettez à jour la configuration de référence (une PR sur le dépôt de doctrine, puis montée de version épinglée dans chaque projet).
- **Noms d'outils** : la doctrine (agents, skills) **ne doit pas citer les noms techniques d'outils** d'un connecteur précis. Elle décrit l'intention (« lister les fils de revue de la PR ») ; le skill de publication fait la correspondance (voir §11). Sinon, chaque renommage casse silencieusement des agents.
- **Avertissements du connecteur** : certains connecteurs signalent eux-mêmes leur dépréciation dans leurs réponses. Demandez aux agents de **remonter** ces avertissements à l'utilisateur plutôt que de les ignorer.
- **Mise à jour des connecteurs locaux** : épinglez la version, testez la nouvelle version sur un poste pilote, puis diffusez.

### 9.3 Checklist d'ajout d'un nouveau connecteur

- [ ] Le besoin est identifié (quel agent, quelle capacité, quel gain par rapport au copier-coller).
- [ ] Le connecteur est officiel ou interne ; sinon, son code a été évalué comme une dépendance.
- [ ] Les flux de données sont acceptables (où transitent-elles ? voir [14 §13](14-securite-confidentialite-et-conformite.md#13-conformité)).
- [ ] Les domaines et outils exposés sont réduits au minimum ; les outils destructifs sont désactivés.
- [ ] L'authentification est OAuth ou un jeton à portée minimale avec expiration.
- [ ] Les agents autorisés sont listés (matrice §5 mise à jour).
- [ ] Les écritures passent par une confirmation du harnais.
- [ ] L'inventaire (§9.1) est mis à jour ; la configuration de référence est livrée par PR sur le dépôt de doctrine.
- [ ] Le mode dégradé correspondant est documenté (§10).

---

## 10. Travailler sans connecteur de forge

Il arrive qu'aucun connecteur n'existe pour votre forge, que sa politique de sécurité l'interdise, ou qu'il soit temporairement indisponible. Le dispositif **ne doit pas échouer** pour autant (P15).

### 10.1 Le mode dégradé

L'agent :

1. **déclare** le mode dégradé dès qu'il le détecte (« connecteur forge indisponible : je travaille en mode local ») ;
2. travaille sur ce qu'il a : diff local (`git diff`), fichiers du dépôt, texte collé par l'utilisateur ;
3. **prépare** tout ce qu'il aurait publié, prêt à coller : résumé de revue, posts de lot, brouillons de tickets, réponse au fil ;
4. éventuellement l'enregistre dans un fichier local non versionné (par exemple sous `docs/reviews/` en brouillon, selon votre convention) ;
5. **liste les étapes manuelles** restantes, dans l'ordre.

**Exemple de fin de rapport en mode dégradé**

```text
Mode dégradé : aucun connecteur de forge disponible. Rien n'a été publié.

Étapes manuelles :
1. Sur la PR n° 42, créer un commentaire général avec le bloc « Résumé » ci-dessus, puis le marquer résolu.
2. Créer un fil par lot (L1, L2, L3) avec les blocs correspondants, en les laissant actifs.
3. Créer le ticket « Factures : arrondi incohérent » avec le bloc « Ticket 1 » (label issu-de-revue).
```

### 10.2 Lire une PR sans connecteur

| Besoin | Alternative sans connecteur |
|---|---|
| Diff de la PR | `git fetch` puis `git diff origin/<cible>...origin/<branche>` |
| Commits | `git log origin/<cible>..origin/<branche>` |
| Fil de revue à traiter | L'utilisateur colle le fil (texte + fichier + ligne) dans la session |
| État de la CI | L'utilisateur colle le log du job en échec |

---

## 11. Quand la doctrine suppose une autre forge que la vôtre

### 11.1 Le problème

Une doctrine reprise d'ailleurs (d'un autre projet, d'un modèle public, d'une version antérieure) contient souvent des consignes liées à une forge précise : noms d'outils de connecteur, vocabulaire (« merge request » ou « pull request »), statuts de fils propres à un produit, appels d'API directs. Si votre forge est différente :

- les agents tentent d'appeler des outils **inexistants** et échouent ;
- ou, pire, ils **inventent** un mode de publication (hallucination) ;
- ou ils publient au mauvais endroit si un connecteur vers une autre forge traîne sur le poste.

**Piège typique** : les agents de plateforme annoncent « branche + commit + PR via le connecteur de la forge X » alors que l'équipe travaille sur une forge Y : ils basculent alors en mode dégradé à chaque fois, sans que personne ne comprenne pourquoi.

### 11.2 La parade : abstraire la publication

La doctrine parle d'**intentions**, et un **seul skill** traduit ces intentions pour votre forge.

| Couche | Contenu | Dépend de la forge ? |
|---|---|---|
| Agents (`review-coordinator`, `review-fix`, `ci-change`…) | « Publier le résumé sur la PR », « répondre au fil », « ouvrir une PR » | **Non** |
| Skill `review-publication` (et `review-thread-fix`) | Le **format** des posts, les statuts attendus (résumé fermé, lots actifs), l'ordre de publication, les règles du §7 | **Non** |
| **Adaptateur de forge** (section dédiée du skill de publication, ou petit skill `forge-adapter` propre à l'entreprise) | La correspondance intention → outil réel du connecteur, ou → appel d'API, ou → étapes manuelles | **Oui — un seul endroit à adapter** |

```yaml
# Format illustratif — table de correspondance de l'adaptateur de forge
forge: forge-interne
intentions:
  lire_pr:              { outil: pr_lire }
  lister_fils:          { outil: pr_fils_lister }
  lire_fil:             { outil: pr_fil_commentaires }
  publier_resume:       { outil: pr_fil_creer, statut_initial: resolu }
  publier_lot:          { outil: pr_fil_creer, statut_initial: actif }
  repondre_fil:         { outil: pr_fil_repondre }
  ouvrir_pr:            { mode: manuel }   # geste humain (P1)
repli: mode_degrade                        # si le connecteur est absent ou en erreur
```

### 11.3 Procédure de mise en conformité

1. **Rechercher** dans la doctrine toute mention d'une forge, d'un nom d'outil de connecteur ou d'une URL d'API.
2. **Remplacer** chaque mention par l'intention correspondante.
3. **Écrire** l'adaptateur pour votre forge (une table comme ci-dessus).
4. **Déclarer** votre forge dans le fichier d'instructions du dépôt (G2) : « Forge : …, PR = …, connecteur : … ou mode dégradé ».
5. **Tester** sur une PR de démonstration : lecture, publication d'un résumé, réponse à un fil.
6. **Versionner** le tout dans le dépôt de doctrine (G1).

---

## 12. Dépannage

| Symptôme | Cause probable | Que faire |
|---|---|---|
| Le connecteur n'apparaît pas dans la liste des outils | Connecteur désactivé, mal déclaré, ou non autorisé pour cet agent | Vérifier la configuration du harnais et la matrice agent × connecteur |
| Demande de réauthentification répétée | Session OAuth expirée ou révoquée | Se reconnecter via l'interface du harnais ; ne pas faire lancer l'authentification par un agent |
| Erreur 401 | Jeton absent, expiré, ou non visible par le harnais | Vérifier la variable d'environnement **dans l'environnement du harnais** (service en arrière-plan) ; renouveler le jeton |
| Erreur 403 | Portée du jeton insuffisante | Comparer la portée aux capacités utilisées ; élargir **au strict nécessaire** |
| Le connecteur local ne démarre pas | Paquet absent, version incompatible, chemin modifié | Réinstaller la version épinglée ; vérifier la commande déclarée |
| Délai dépassé | Réseau lent, réseau d'entreprise, service saturé | Réessayer une fois ; sinon passer en mode dégradé |
| L'agent appelle un outil qui n'existe pas | Doctrine qui cite une autre forge ou un ancien nom d'outil | Voir §11 ; corriger la doctrine dans le dépôt de doctrine |
| L'agent dit « publié » mais rien n'apparaît | Échec partiel non remonté, mauvaise PR ciblée | Exiger la confirmation chiffrée (§7 règle 7) avec les liens ; vérifier le numéro de PR |
| Avertissement de dépréciation dans les réponses | Version d'API en fin de vie | Mettre à jour l'inventaire (§9) et planifier la migration |
| Trop d'outils, agent lent ou confus | Tous les domaines chargés | Restreindre domaines et outils (§6) |

---

## 13. Adapter à votre contexte

### 13.1 Décisions à prendre

| Décision | Options | Pour | Contre | Recommandation |
|---|---|---|---|---|
| **Quels services connecter en premier** | Tout d'un coup / forge + ticketing d'abord / rien (copier-coller) | Forge + ticketing couvrent l'essentiel du cycle | Tout d'un coup multiplie les risques et la configuration | **Forge et ticketing en lecture d'abord**, écriture ensuite, puis doc officielle et CI |
| **Écriture autorisée ou lecture seule** | Lecture seule partout / écriture pour quelques agents avec confirmation | Lecture seule = risque minimal | Perte du gain de publication | Démarrer en **lecture seule**, ouvrir l'écriture agent par agent après le pilote |
| **Connecteurs distants ou locaux** | Distants (éditeur) / locaux (paquets) / internes | Distant = zéro installation ; local = données qui ne transitent pas par un tiers | Distant = confiance dans l'hébergeur ; local = maintenance | Selon votre politique de flux ; préférer l'**officiel** |
| **Mode d'authentification** | OAuth / jeton personnel / compte de service | OAuth : pas de secret à gérer | Disponibilité selon le connecteur | **OAuth**, sinon jeton personnel à portée minimale ; pas de compte de service partagé |
| **Où vit la configuration** | Versionnée dans le dépôt (sans secret) / locale par poste / distribuée depuis le dépôt de doctrine | Versionnée ou distribuée = homogène | Locale = dérive entre postes | **Distribuée depuis le dépôt de doctrine** (G1), voir [15](15-mise-en-place-technique.md#13-options-de-configuration) |
| **Labels des contenus IA** | `issu-de-revue`, « proposé par IA », autre | Cohérence de recherche et de mesure | — | Choisir **une fois**, outiller la recherche de doublons dessus |

### 13.2 Points de variation

- **Ticketing intégré à la forge** : si vos tickets vivent dans la forge, un seul connecteur suffit ; gardez néanmoins des droits distincts pour la lecture des tickets et la publication sur les PR.
- **Wiki absent** : la doctrine vit dans le dépôt (`docs/`), ce qui est préférable.
- **Réseau restreint** : si les connecteurs distants sont bloqués, privilégiez des connecteurs locaux ou internes, ou assumez le mode dégradé.
- **Forte contrainte de confidentialité** : connecteurs en lecture seule, aucune donnée de production accessible, journalisation des appels d'outils côté harnais.

---

## 14. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md) (P1, P4, P5, P6, P13, P15)
- [03 — Architecture de référence](03-architecture-de-reference.md)
- [04 — Catalogue des agents](04-catalogue-des-agents.md)
- [05 — Catalogue des skills](05-catalogue-des-skills.md) (`review-publication`, `review-thread-fix`)
- [09 — Revue de code assistée](09-revue-de-code-assistee.md) (publication sur la PR)
- [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md)
- [15 — Mise en place technique](15-mise-en-place-technique.md) (installer et configurer les connecteurs)
- [16 — FAQ et dépannage](16-faq-et-depannage.md)
- [21 — Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md)
- [23 — Choisir son outillage](23-choisir-son-outillage.md)
- Modèles : [post de lot](modeles/modele-post-de-lot.md), [réponse à un fil de revue](modeles/modele-reponse-fil-de-revue.md), [ticket issu de revue](modeles/modele-ticket-issu-de-revue.md)
