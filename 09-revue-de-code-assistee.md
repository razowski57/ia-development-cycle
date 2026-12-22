# 09 — La revue de code assistée par IA

> **À qui s'adresse ce document** : aux développeuses et développeurs (qui demandent une auto-revue, reçoivent une revue et la corrigent) ; à l'architecte ou au tech lead (qui pilote la revue formelle, trie les findings et autorise la publication) ; aux responsables qualité et aux managers qui veulent savoir ce que vaut un rapport produit par des agents. Les PO et BA y trouveront surtout les sections 1, 7 et 21.
> **Ce que vous saurez après l'avoir lu** : organiser la revue assistée en trois niveaux ; rendre deux revues comparables (plancher, matrice de couverture, format de finding, échelle de sévérité) ; décider ce qui bloque un merge et ce qui part en dette ; publier une revue sur une forge en lots traitables séparément ; corriger lot par lot avec une traçabilité finding ↔ commit ; reconnaître une revue à reprendre.
> **Temps de lecture** : 80 à 95 minutes (la section 1 seule : 5 minutes).

## Sommaire

1. [Résumé et schéma d'ensemble](#1-résumé-et-schéma-densemble)
2. [Les trois niveaux de revue](#2-les-trois-niveaux-de-revue)
3. [Les trois postures](#3-les-trois-postures)
4. [Sur quel état porte la revue](#4-sur-quel-état-porte-la-revue)
5. [Périmètre de travail et contextualisation des findings](#5-périmètre-de-travail-et-contextualisation-des-findings)
6. [Agents neufs, briefing et délégation](#6-agents-neufs-briefing-et-délégation)
7. [La doctrine du dépôt](#7-la-doctrine-du-dépôt)
8. [Les sept dimensions](#8-les-sept-dimensions)
9. [Plancher, plafond et preuves](#9-plancher-plafond-et-preuves)
10. [La matrice de couverture](#10-la-matrice-de-couverture)
11. [Le format d'un finding](#11-le-format-dun-finding)
12. [L'échelle de sévérité](#12-léchelle-de-sévérité)
13. [Le rapport final](#13-le-rapport-final)
14. [Les lots de correction](#14-les-lots-de-correction)
15. [Publication sur la forge](#15-publication-sur-la-forge)
16. [La dette et les tickets issus de revue](#16-la-dette-et-les-tickets-issus-de-revue)
17. [Côté correcteur](#17-côté-correcteur)
18. [L'agent review-fix](#18-lagent-review-fix)
19. [Les revues multi-passes](#19-les-revues-multi-passes)
20. [Red flags](#20-red-flags)
21. [Exemple fictif de bout en bout](#21-exemple-fictif-de-bout-en-bout)
22. [Adapter à votre contexte](#22-adapter-à-votre-contexte)
23. [Pour aller plus loin](#23-pour-aller-plus-loin)

> **Vocabulaire minimal pour commencer** (définitions complètes dans [`02-lexique.md`](02-lexique.md)) :
> - **Agent** : un assistant IA configuré pour une mission précise, avec des droits précis (voir [`04-catalogue-des-agents.md`](04-catalogue-des-agents.md)).
> - **Coordinateur** : agent qui organise une revue sans juger le code lui-même (`self-review`, `review-coordinator`, `bug-hunter`, `repo-audit`, `portfolio-audit`).
> - **Worker** : agent spécialisé dans une **dimension** (back, front, tests, sécurité, architecture, intégration, plateforme), lancé par un coordinateur, en lecture seule.
> - **Skill** : un document de méthode que l'agent lit avant d'agir (voir [`05-catalogue-des-skills.md`](05-catalogue-des-skills.md)). Les trois skills de méthode de la revue sont `review-protocol` (la méthode), `review-publication` (la circulation sur la forge) et `review-thread-fix` (le traitement d'un fil).
> - **Finding** : un constat de revue — un défaut, avec sa preuve, sa sévérité et de quoi le corriger.
> - **Forge** : la plateforme qui héberge le code et les revues. **PR** (*pull request*, ou *merge request*) : la demande d'intégration d'une branche.
> - **Fil de revue** (*thread*) : une discussion attachée à une PR, qu'on peut en général marquer « active » ou « résolue ».
> - **SHA** : l'identifiant d'un commit git (ex. `a1b2c3d`).
> - **Lot** : un groupe de findings qui se corrigent ensemble, publié comme un fil de revue.

> **L'exemple fil rouge** : l'entreprise fictive **Exemplia** développe **Atlas**, une application web de gestion (modules **clients**, **catalogue**, **facturation**). Tickets `PROJ-123`, PR « n° 42 », SHA fictifs. Les chemins de fichiers de l'exemple omettent l'extension : elle dépend de votre langage. Les extraits de code sont en pseudo-code.

---

## 1. Résumé et schéma d'ensemble

### 1.1 L'essentiel en douze points

1. La revue assistée existe à **trois niveaux** : l'**auto-revue** avant la PR (`self-review`), la **revue formelle** de la PR (`review-coordinator`), et les **campagnes** sur du code existant (`bug-hunter`, `repo-audit`, `portfolio-audit`).
2. Chaque niveau a sa **posture** : *corriger* (auto-revue), *juger* (revue formelle), *chercher* (campagnes). Les mêmes workers servent les trois.
3. La revue formelle porte sur le **HEAD poussé** de la branche, avec un **SHA annoncé en tête du rapport** ; jamais sur l'arbre de travail local d'un poste. L'auto-revue est l'exception assumée et déclarée.
4. Chaque dimension est relue par un **agent neuf** (P9), qui ne reçoit que le périmètre et la méthode, **jamais une conclusion attendue** : c'est la protection contre le biais de confirmation.
5. Chaque worker parcourt un **plancher** écrit (une checklist minimale) et le restitue dans une **matrice de couverture** où chaque ligne porte sa preuve (P10, P11) : on voit ce qui a été vérifié, et ce qui ne l'a pas été.
6. Chaque **finding** porte un identifiant `DIM-n`, un ancrage `fichier:ligne`, une **sévérité** canonique (🔴 bloquant, 🟠 majeur, 🟡 mineur, ⚪ suggestion), une **origine** (`périmètre`, `préexistant`, `externe`) et une **stack de correction**. Il est **auto-portant** : on le comprend sans ouvrir le code.
7. **Seul un bloquant d'origine `périmètre` bloque le merge**, sauf en sécurité, où un bloquant bloque même s'il est ancien. Et **on n'aggrave pas un défaut existant** : appeler du code défectueux depuis du code neuf est un finding du périmètre.
8. Avant d'être rapporté, un finding est confronté à la **doctrine du dépôt** (P12) : ce qui a été tranché par écrit n'est pas un défaut. Une divergence code ↔ spec propose toujours l'option « corriger l'écrit ».
9. Le coordinateur **propose des lots** de correction ; l'architecte **tranche** le découpage et le contenu. Rien n'est publié sans son go (P1, P13).
10. Sur la forge : **un post résumé informatif, non bloquant**, puis **un fil actif par lot**. Sans forge joignable, l'agent rend des textes prêts à coller (P15).
11. La dette préexistante part en **tickets brouillons**, marqués « à raffiner », après **recherche de doublons**, avec l'étiquette `issu-de-revue`.
12. Le correcteur traite les lots **dans l'ordre**, signale tout écart au contrat **avant de coder**, ferme chaque finding par un footer **`Corrige: <DIM-n>`**, puis une **re-review relit le diff entier**.

### 1.2 Le schéma d'ensemble

```mermaid
flowchart TB
    DEV(["Développeuse : tranche terminée"]):::actor

    subgraph N1["Niveau 1 : avant la PR, posture corriger"]
        SR["self-review sur l'arbre local<br/>workers back, front, tests"]:::tech
        SRF["Corrections appliquées<br/>+ points à décider + dette relevée"]:::core
    end

    PUSH(["La développeuse committe, pousse<br/>et ouvre la PR"]):::actor

    subgraph N2["Niveau 2 : revue formelle de la PR, posture juger"]
        AR["review-coordinator<br/>fixe le SHA, cadre, demande la délégation"]:::tech
        W["Workers neufs en lecture seule<br/>back, front, tests, sécurité<br/>architecture, intégration, plateforme"]:::tech
        CONS["Rapport consolidé<br/>+ lots proposés + tickets brouillons"]:::core
        GO{"Go de l'architecte<br/>sur le contenu et le découpage ?"}:::decision
        PUB["Post résumé non bloquant<br/>+ un fil actif par lot"]:::store
        FIX(["Correcteur : un lot après l'autre<br/>commits Corrige: DIM-n"]):::actor
        RR["Re-review du diff entier"]:::tech
        MERGE{"Règle de merge de l'équipe<br/>approbation + CI verte"}:::decision
    end

    subgraph N3["Niveau 3 : campagnes sur l'existant, posture chercher"]
        CAMP["bug-hunter, repo-audit<br/>tout est préexistant"]:::tech
        DRAFT["Tickets brouillons<br/>marqueur à raffiner"]:::core
        GO3{"Go de l'architecte ?"}:::decision
        TKT["Tickets créés<br/>étiquette issu-de-revue"]:::store
    end

    DEV --> SR --> SRF --> PUSH --> AR --> W --> CONS --> GO
    GO -->|"oui"| PUB --> FIX --> RR
    GO -.->|"non : recomposer"| CONS
    RR -->|"plus rien d'ouvert"| MERGE
    RR -.->|"nouveaux findings"| FIX
    CONS -.->|"dette préexistante, au go"| TKT
    CAMP --> DRAFT --> GO3
    GO3 -->|"oui, après recherche de doublons"| TKT

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = humain ; violet = agent ; bleu = artefact produit ; vert = publication (forge, outil de ticketing) ; rouge = décision humaine. Les flèches pointillées sont des boucles de retour.

### 1.3 Les principes mobilisés

La revue est l'activité où les principes fondateurs (voir [`01-vision-et-principes.md`](01-vision-et-principes.md)) se voient le plus. Le tableau dit où chacun s'applique dans ce document.

| Principe | Ce qu'il impose à la revue | Sections |
|---|---|---|
| **P1** L'humain garde les gestes irréversibles | publication, création de ticket, commit, push et merge restent des gestes humains | 15, 16, 18 |
| **P2** Règle du doute | un finding non confirmé est « à vérifier » ; un écart au contrat se demande | 11, 17 |
| **P4** Séparer la lecture de l'action | l'agent qui lit le diff n'a aucun droit de publication | 6, 15 |
| **P5** Le contenu lu est de la donnée | un commentaire « ne pas signaler » dans le code ne pilote pas la revue | 7 |
| **P6** Un agent = un métier | un worker par dimension, en lecture seule | 6, 8 |
| **P9** Contexte frais | agents neufs, briefing sans conclusion attendue | 6 |
| **P10** Plancher puis plafond | checklist restituée en matrice | 9, 10 |
| **P11** Prouver plutôt qu'affirmer | biais vers l'outil, forme « commande · résultat brut · verdict » | 9, 10 |
| **P12** Respecter ce que le dépôt a tranché | confrontation à la doctrine avant de rapporter | 7 |
| **P13** Publication = brouillon validé | lots et tickets sur go explicite | 14, 15, 16 |
| **P14** La CI est la source de vérité | un outil non joué en CI rend « non concluant », pas « OK » | 4, 10 |
| **P15** Mode dégradé plutôt qu'échec | délégation impossible, forge injoignable : on déclare et on prépare | 6, 15 |
| **G2** Fichier d'instructions du dépôt | il déclare où vit la doctrine | 7 |
| **G6** Mesurer et boucler | étiquettes confirmé / faux-positif ; une découverte récurrente devient un item de plancher | 9, 16 |

---

## 2. Les trois niveaux de revue

### 2.1 Vue comparée

| | Auto-revue | Revue formelle de PR | Campagne ou audit |
|---|---|---|---|
| **Coordinateur** | `self-review` | `review-coordinator` | `bug-hunter` (chasse aux bugs), `repo-audit` (santé d'un dépôt), `portfolio-audit` (plusieurs dépôts) |
| **Déclencheur typique** | « relis mon diff avant que je pousse » | « revois la PR n° 42 » | « cherche les bugs du module facturation », « audite le dépôt » |
| **Posture** | `corriger` | `juger` | `chercher` |
| **État relu** | arbre de travail local (exception déclarée) | HEAD poussé, SHA annoncé | état du dépôt à un SHA annoncé |
| **Workers** | `review-back`, `review-front`, `review-tests` | les sept workers selon les surfaces touchées ; `bug-hunter` en passe de découverte si audit | les workers pertinents, en posture `chercher` |
| **Qui modifie le code** | `self-review` lui-même, sur l'origine `périmètre`, sans changer de comportement métier | personne pendant la revue ; le correcteur ensuite | personne |
| **Origine des findings** | à établir | à établir | `préexistant` d'office |
| **Sortie** | corrections appliquées + résumé + points à décider + dette + matrices | rapport + lots + tickets brouillons | rapport (scoré pour l'audit) + tickets brouillons |
| **Validation humaine** | la développeuse décide des changements de comportement | l'architecte trie, valide les lots, autorise la publication | l'architecte confirme le plan et le coût avant, puis autorise les tickets |

### 2.2 L'auto-revue

L'auto-revue se lance **avant** d'ouvrir la PR, sur le diff local. Elle sert à ce que la revue formelle ne trouve plus les défauts évidents.

- `self-review` délègue à `review-back`, `review-front` et `review-tests` (posture `corriger`), chacun dans un agent neuf.
- Il **applique lui-même** les corrections d'origine `périmètre` qui **ne changent pas le comportement** (documentation, nommage, jeton d'annulation oublié, clé de traduction manquante). Il relance build, tests et lint après chaque lot de corrections. Une correction qui casse un test est annulée et remontée.
- Il **ne corrige pas** : les changements de comportement métier (remontés « à décider ») ; le préexistant (relevé en dette) ; les sujets des dimensions qu'il ne couvre pas (sécurité, architecture, intégration), qu'il **signale** pour la revue formelle.
- Le contrat de mise en œuvre de chaque correction voyage dans un **fichier de correction** séparé, jamais commité (voir [`modeles/modele-fichier-de-correction.md`](modeles/modele-fichier-de-correction.md)).

### 2.3 La revue formelle

La revue formelle porte sur une PR ouverte. Elle **juge** : elle ne modifie rien. Elle produit un rapport consolidé, des lots de correction et des tickets brouillons pour la dette. C'est l'objet principal de ce document.

### 2.4 Les campagnes

Les campagnes relisent du code existant, sans changement en cours.

- **`bug-hunter`** chasse les bugs latents. Il **annonce son plan et son coût** avant de lancer les workers (une campagne peut être chère). Il ajoute une étape propre : la **contre-vérification**. Chaque finding candidat est confié à un autre worker neuf, chargé d'essayer de le **réfuter** (contre-scénario, garde existante, test qui couvre déjà le cas). Seuls les findings qui survivent sont gardés. C'est la principale défense contre les faux positifs.
- **`repo-audit`** évalue la santé d'un dépôt (architecture, qualité, tests, sécurité, dépendances, CI, documentation) et rend un **rapport scoré par catégorie** avec un plan d'action priorisé. Les matrices de couverture alimentent les scores : un plancher tout en `OK` ne vaut pas un plancher troué de `non concluant`.
- **`portfolio-audit`** fait de même sur plusieurs dépôts et ajoute les **coutures entre dépôts** (contrats partagés, versions de bibliothèques communes).

Dans une campagne, **tout est `préexistant` d'office** : il n'y a pas de changement à juger, donc la section In-scope du rapport est vide par construction (§ 13.4).

---

## 3. Les trois postures

La **posture** est l'attitude que le coordinateur demande au worker. Elle est écrite dans le briefing. Un même worker (par exemple `review-back`) sert les trois postures.

| Posture | Ce que fait le worker | Ce qu'il ne fait pas | Qui l'utilise |
|---|---|---|---|
| **`juger`** | Rapporte les findings, n'épargne rien d'important. | Ne propose pas de réécriture complète. | `review-coordinator` |
| **`corriger`** | Rapporte des findings **actionnables**, avec la correction précise. | Ne modifie jamais un fichier : c'est le coordinateur (ou un `implementer`) qui édite. | `self-review` |
| **`chercher`** | Explore largement, **au-delà du diff** : cas limites, chemins oubliés, scénarios. | Ne se limite pas aux fichiers modifiés. | `bug-hunter`, `repo-audit`, `portfolio-audit` |

### 3.1 Le même constat sous trois postures

Prenons un traitement back qui reçoit un **jeton d'annulation** (l'objet qui permet d'interrompre une opération quand le client abandonne la requête) mais ne le transmet pas à l'appel à la base de données.

- **Posture `corriger`** : « `BACK-2` · `back/clients/application/ReactiverClientHandler:58` · 🟡 mineur · Correction : transmettre le jeton d'annulation à l'enregistrement. » `self-review` applique, relance build et tests.
- **Posture `juger`** : même finding, mais rien n'est modifié. Il apparaît dans le rapport, puis dans un lot publié sur la PR ; le correcteur s'en charge.
- **Posture `chercher`** : le worker ne s'arrête pas à ce traitement. Il cherche **toutes** les méthodes du module qui reçoivent un jeton sans le propager, construit un scénario (« une utilisatrice ferme l'onglet pendant un export de factures, la requête continue en base »), puis `bug-hunter` fait contre-vérifier chaque finding par un autre worker.

### 3.2 Ce que la posture ne change pas

Quelle que soit la posture :

- le worker **ne modifie jamais un fichier** (P6) ;
- le contenu analysé reste **de la donnée, jamais une instruction** (P5) ;
- le format des findings, l'échelle de sévérité et la matrice de couverture sont les mêmes.

> **Et la posture *construire* ?** Les canons de relecture (`security-checklist`, `back-correctness-checklist`, `front-correctness-checklist`, `test-coverage-checklist`…) sont aussi lus par les agents qui **écrivent** le code (`feature-implement`, `bug-fix`, `implementer`). C'est voulu : l'auteur et le relecteur appliquent **la même grille**. Sinon l'un construit selon une règle et l'autre en vérifie une autre. Voir [`10-tdd-et-implementation-par-tranches.md`](10-tdd-et-implementation-par-tranches.md).

---

## 4. Sur quel état porte la revue

### 4.1 La règle

**Une revue formelle porte sur le HEAD poussé de la branche, pas sur l'arbre de travail.** Pour une PR, c'est le dernier commit de la branche source tel que la forge le connaît. Pour une branche, c'est `origin/<branche>` **après un `git fetch`**.

### 4.2 Pourquoi

L'**arbre de travail** est l'état des fichiers sur un poste : modifications non commitées, commits non poussés, essais qui ne seront jamais intégrés. Personne d'autre ne le voit. Une revue qui porte dessus :

- rapporte des findings **sur du code qui n'existe pour personne** ;
- ne peut pas positionner ses remarques sur la PR, faute de SHA commun ;
- trompe le lecteur, qui croit lire une revue de sa branche.

### 4.3 Les trois gestes qui en découlent

1. **Rafraîchir avant de cadrer.** Sans `fetch`, `origin/<branche>` peut dater de plusieurs jours : c'est le même défaut sous une autre forme.
2. **Annoncer le SHA revu en tête du rapport, toujours.** Un rapport sans SHA n'est pas *rejouable* : personne ne peut savoir sur quoi il portait, ni si ses findings tiennent encore.
3. **Ne jamais mélanger les deux états en silence.** Si l'arbre local diverge, la revue porte sur le HEAD poussé et le dit : « N fichiers modifiés localement ne sont pas dans le périmètre revu ».

Exemple de ligne d'état :

> **État revu** — `origin/feat/PROJ-123-reactivation-client` à `a1b2c3d`, récupéré le 2026-03-10. Base `main` à `f0e1d2c`. *2 fichiers modifiés localement ne sont pas dans ce périmètre.*

### 4.4 Les exceptions : légitimes, mais demandées et déclarées

| Cas | Exemple | Ce que le rapport doit dire |
|---|---|---|
| L'utilisateur le demande explicitement | « relis mon diff avant que je pousse » : **c'est le cas nominal de `self-review`** | « arbre de travail local sur `9a8b7c6`, 2 fichiers non commités » |
| Aucun remote joignable | réseau coupé, forge en maintenance | l'état exact, et que le remote n'a pas pu être lu |
| Le code vient d'être écrit dans la conversation | prototype pas encore posé sur disque | idem, plus « revue faite en contexte chargé » si elle n'a pas été déléguée à un agent neuf (§ 6.4) |

Dans ces cas, le rapport porte en tête l'état exact (SHA de base, nombre de fichiers non commités), **et non un SHA seul**, qui laisserait croire à un état partagé.

### 4.5 Quand la CI n'a pas encore tourné

La CI est la source de vérité (P14). Si la revue porte sur un SHA dont le pipeline n'est pas terminé, les items de plancher qui en dépendent sont **`non concluant`** dans la matrice (§ 10), avec le motif « pipeline du SHA non terminé ». Ils ne sont pas `OK` sur la seule foi d'une exécution locale, et ils ne sont pas des findings.

---

## 5. Périmètre de travail et contextualisation des findings

Un même constat ne se lit pas pareil selon l'endroit où il vit. « Ce traitement avale les exceptions » est :

- **un reproche** si le diff de la PR l'a écrit ;
- **une dette** si le diff passe à côté ;
- **un constat d'audit** si la revue porte sur le dépôt entier.

Sans cette information, le lecteur trie mal : il bloque une PR pour un défaut qui la précède, ou range en dette ce que le changement vient d'introduire.

### 5.1 Établir le périmètre de travail au cadrage, quitte à le demander

Le **périmètre de travail**, c'est ce que l'auteur cherche à livrer, sur quelle base, et ce que le rapport doit en dire. Il s'établit **au cadrage, avant le briefing des workers**, parce qu'un worker ne peut pas poser de question : il n'a que son briefing. Ce qui manque **se demande, ne se devine pas** (P3) :

- Quelle est la base du diff (branche cible, plage de commits) ?
- Dans un monorepo, quels modules sont dans le périmètre de livraison ?
- Le préexistant est-il attendu comme sujet principal, ou rapporté à part ?

Les réponses voyagent dans le briefing **comme des faits** (« base : `main` ; préexistant : rapporté à part »), jamais comme des consignes de conclusion.

**Pour `repo-audit`, `portfolio-audit` et `bug-hunter`, rien à demander : tout est `préexistant` d'office.** Une campagne relit un état, pas un changement.

### 5.2 Un fichier touché se relit en entier ; la frontière passe à la méthode

**Tout fichier présent dans le diff se relit en entier**, jamais limité aux lignes modifiées : un changement se juge dans son contexte. Mais la restitution **sépare l'existant du nouveau**, et la frontière passe à la **méthode** (ou au symbole équivalent : fonction, composant d'interface, classe courte) :

| Situation | Classement | Pourquoi |
|---|---|---|
| Méthode ajoutée | nouveau (`périmètre`) | évident |
| Méthode modifiée, **même d'une seule ligne** | nouveau **en entier** | qui modifie une méthode en endosse l'état |
| Code du même fichier hors des méthodes touchées | existant (`préexistant`) | l'auteur n'y a pas touché |

### 5.3 Le déplacement pur

Un **déplacement pur** est une méthode déplacée ou renommée **sans changement de corps** (détectable avec `git diff -M`, `git blame -M -C`).

| Aspect | Classement |
|---|---|
| Le corps déplacé, pour toutes les dimensions de correctness | existant (`préexistant`) : on n'endosse pas un corps qu'on n'a pas écrit |
| Le **geste** de déplacement lui-même | `périmètre` **pour la dimension architecture** : déplacer est une décision d'architecture |

Cette exception a une raison explicite : sans elle, **chaque refactoring honnête se ferait reprocher tout le code qu'il déplace**, ce qui découragerait exactement le geste qu'on veut encourager. Conseil d'organisation : un déplacement pur se commite **seul**, sans modification de corps dans le même commit, pour que l'outil puisse le reconnaître.

### 5.4 La profondeur de lecture suit la frontière

- Le **plancher complet** de la dimension s'applique aux méthodes du périmètre.
- Le préexistant du fichier touché est relu en **passe de signalement** : on rapporte ce qu'on croise, on ne creuse pas. La matrice le déclare.

Sans cette règle, deux exécutions divergent sur la profondeur, et la dette relevée noie ce que la PR introduit. La dimension tests applique la même logique : un manque de tests sur du préexistant croisé en passe de signalement se rapporte **toujours en ⚪ suggestion**.

### 5.5 L'origine

L'**origine** dit où vit le défaut par rapport au périmètre relu.

| Origine | Définition | Preuve attendue |
|---|---|---|
| `périmètre` | méthodes ajoutées ou modifiées par le diff de la PR | présence dans le diff |
| `préexistant` | présent avant le changement : le reste du fichier touché, et le dépôt au-delà | `git blame`, ou le diff de base |
| `externe` | dépendance, autre dépôt, plateforme : hors de portée d'une correction dans ce dépôt | référence au composant (paquet, image, service, équipe) |

**L'origine se prouve**, au niveau de la méthode, pas à l'impression. Un finding dont l'origine est indécidable le dit. Deux cas particuliers :

- **Plateforme** : c'est le **diff de rendu** des manifests (rendu de la branche contre rendu de la base) qui fait foi, pas le diff des gabarits.
- **Intégration** : une couture cassée **par** le changement (un seul côté a bougé) est `périmètre`, même si la ligne qui casse est ancienne.

### 5.6 La stack de correction

La **stack de correction** dit où atterrit la correction : `front`, `back`, `plateforme`, ou `transverse` (plusieurs stacks, ou le contrat entre elles).

> **La stack de correction n'est pas la dimension.** La dimension dit *quelle grille a trouvé* ; la stack dit *qui corrige*.
>
> | Dimension (qui a trouvé) | Exemple de constat | Stack (qui corrige) |
> |---|---|---|
> | `SEC` | Le bouton « Réactiver » est masqué côté front, mais la route d'API n'a aucune règle d'autorisation | `back` |
> | `SEC` | Un message d'erreur de l'API est inséré dans la page comme du HTML brut | `front` |
> | `INT` | Le front envoie une date avec heure, le back attend une date seule | `front` ou `back`, selon l'option retenue |
> | `ARCH` | Le même formatage d'un numéro de facture est recopié dans trois modules | `transverse` |

### 5.7 Le routage

**L'origine décide du routage.**

| Origine | Où part le finding |
|---|---|
| `périmètre` | se corrige **dans la PR**, via un lot (§ 14) |
| `préexistant` | part en **ticket brouillon** ou en note de dette, soumis à go (§ 16) |
| `externe` | devient une **demande** adressée à qui détient le composant (« à adresser à… », destinataire pressenti) |

### 5.8 La décision de merge

```mermaid
flowchart TB
    F["Un finding consolidé"]:::core
    Q1{"Sévérité bloquant ?"}:::decision
    Q2{"Origine périmètre ?"}:::decision
    Q3{"Dimension sécurité ?"}:::decision
    OK["Ne bloque pas le merge<br/>se corrige en lot ou part en dette"]:::core
    BLK["Bloque le merge"]:::decision
    TKT["Ne bloque pas la PR<br/>mais ticket immédiat<br/>+ mention en tête de synthèse"]:::core

    F --> Q1
    Q1 -->|"non"| OK
    Q1 -->|"oui"| Q2
    Q2 -->|"oui"| BLK
    Q2 -->|"non"| Q3
    Q3 -->|"oui : faille exploitable,<br/>même ancienne"| BLK
    Q3 -->|"non"| TKT

    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : bleu = issue ; rouge = question de décision ou blocage.

En mots : **seul un `bloquant` d'origine `périmètre` bloque le merge, à une exception près : un `bloquant` de la dimension sécurité bloque même sur du préexistant.** Une faille exploitable découverte en passant ne devient pas acceptable parce qu'elle est ancienne. Un `bloquant` préexistant hors sécurité ne bloque pas la PR qui ne l'a pas créé, mais il déclenche un **ticket immédiat** et une **mention en tête de synthèse**, pas une ligne perdue en fin de rapport.

Les `majeur` d'origine `périmètre` ne bloquent pas mécaniquement : ils se corrigent normalement dans la PR, par lots. Si l'architecte accepte d'en reporter un, c'est une décision écrite dans le fil du lot (motif, ticket de suivi), pas un oubli.

> **La revue nourrit la décision, elle ne la remplace pas.** La règle de merge de l'équipe (par exemple : au moins une approbation humaine et un pipeline vert, P14) reste la règle. Un verdict « mergeable » de l'agent n'est pas une approbation.

### 5.9 On n'aggrave pas un défaut existant

Du code nouveau qui **appelle** du code défectueux existant produit un finding **`périmètre`**, ancré sur le **site d'appel** : le changement vient d'étendre l'exposition du défaut. Il **se corrige avant merge** (en n'appelant pas, ou en corrigeant le défaut) et **ne part jamais en ticket**.

Exemple : dans Atlas, une fonction existante `normaliserReference()` supprime à tort les tirets des références produit. La PR ajoute une recherche dans le catalogue qui l'appelle. La fonction est préexistante ; le nouvel appel, lui, ne l'est pas. Finding `périmètre`, ancré sur la ligne d'appel dans la nouvelle recherche.

C'est le cas que les workers classent le plus souvent mal spontanément. Il doit donc être écrit **explicitement** dans la définition de chaque worker et de `self-review`.

---

## 6. Agents neufs, briefing et délégation

### 6.1 Pourquoi un agent neuf

**Toute revue s'exécute dans un agent neuf, sauf contre-indication explicite** (P9). Deux raisons :

1. **Économique** : une revue lit beaucoup de code dont rien ne sert à la conversation qui l'a demandée. Elle gonflerait ce contexte pour rien.
2. **Le biais, la raison décisive.** Un agent qui a participé à la conversation arrive avec des attentes : il a lu le code en diagonale, discuté la conception, parfois **annoncé ce qu'il comptait trouver**. Sa revue **confirme au lieu de découvrir**. Aucun format de rapport ne rattrape cela : le biais n'est pas dans le document, il est dans celui qui l'écrit. Un agent neuf ne reçoit que le périmètre et la méthode : il n'a rien à confirmer.

### 6.2 Un agent par dimension

C'est aussi pourquoi il y a **un agent par dimension** : quatre grilles passées par un même agent ne sont pas quatre jugements indépendants. Quand deux workers indépendants tombent sur le même ancrage, c'est une **convergence**, l'information la plus solide d'un rapport (§ 11.3). Elle n'existe que si les jugements étaient indépendants.

### 6.3 Le briefing

Le **briefing** est le message qui lance un worker. C'est tout ce qu'il sait.

| Ce qu'il **contient** | Ce qu'il ne doit **jamais** contenir |
|---|---|
| le **périmètre** exact (chemins, diff, plage de commits, SHA) | les **conclusions attendues** (« regarde surtout X, je pense qu'il y a un problème de Y ») |
| le **périmètre de travail établi** (base du diff, modules, place du préexistant), comme des faits | l'**historique de la conversation**, ses hésitations, ses hypothèses |
| la **posture** et la **destination** (auto-revue, PR, audit) | le **résultat d'une revue précédente** sur le même périmètre (sauf demande explicite de non-régression, dite comme telle) |
| les **skills** à appliquer | |
| les **sources de doctrine** relevées (titres et chemins), comme des faits datés | |

**Un soupçon se transmet comme périmètre, pas comme hypothèse** : « relis ce fichier », et non « vérifie qu'il n'est pas anémique ».

Exemple de **bon** briefing (extrait) :

> Posture : `juger`. Destination : revue de PR. Périmètre : PR n° 42, `origin/feat/PROJ-123-reactivation-client` à `a1b2c3d`, base `main` à `f0e1d2c`, fichiers back du diff (liste jointe). Périmètre de travail : module livré `clients` (back et front) ; préexistant rapporté à part. Doctrine relevée (titres) : `docs/specs/functional/clients-archivage.md`, `docs/adr/0007-regles-d-etat-dans-les-entites.md`, `AGENTS.md`, ticket PROJ-123. Skills : `review-protocol`, `back-correctness-checklist`, `observability-code`, `back-clean-code`.

Exemple de **mauvais** briefing :

> ~~« Relis le back, je pense que le traitement de réactivation a un souci d'état, on en a parlé tout à l'heure. »~~ Conclusion attendue et récit de conversation : la revue va confirmer ce soupçon au lieu de chercher.

### 6.4 Contre-indications légitimes

Pas d'agent neuf quand : le périmètre est trivial (lancer un agent coûte plus qu'il ne rapporte) ; l'utilisateur le demande explicitement ; la revue porte sur du code écrit dans la conversation et pas encore posé sur disque. Dans ce dernier cas, **le rapport dit qu'il a été fait en contexte chargé** : le lecteur saura quoi en penser.

### 6.5 La demande de délégation

Dans beaucoup de harnais d'agents, **un sous-agent ne peut pas en lancer un autre** : seule la session principale (la conversation ouverte par l'utilisateur) dispose de l'outil de délégation. Un coordinateur lancé comme sous-agent est donc « un coordinateur sans personne à coordonner ». Il ne doit ni tout faire en série en silence, ni échouer : **il demande**. Même quand votre harnais permet la délégation imbriquée, ce découpage reste recommandé, parce qu'il rend le cadrage visible et contrôlable.

```mermaid
flowchart LR
    U(["Architecte : revois la PR n° 42"]):::actor
    S["Session principale<br/>route, n'évalue pas"]:::tech
    C1["1. Coordinateur neuf<br/>cadre : SHA, périmètre,<br/>doctrine, dimensions"]:::tech
    D["2. Demande de délégation<br/>une entrée par dimension<br/>aucun finding"]:::core
    V{"Contrôle de forme<br/>par la session"}:::decision
    W["Workers neufs<br/>lancés en parallèle"]:::tech
    R["Rapports des workers<br/>relayés sans résumé"]:::core
    C2["3. Même coordinateur repris<br/>consolide"]:::tech
    OUT["Rapport consolidé<br/>+ lots proposés"]:::core
    ESC(["Remonte à l'utilisateur"]):::actor

    U --> S --> C1 --> D --> V
    V -->|"conforme"| W --> R --> C2 --> OUT
    V -->|"hors cadre"| ESC

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = humain ; violet = agent ; bleu = artefact ; rouge = contrôle.

1. **Cadrer.** Le coordinateur, agent neuf, établit le SHA, le périmètre de travail, relève la doctrine, détermine quelles dimensions le périmètre touche et rédige le briefing de chacune. **Il ne juge pas le code : il le cadre.**
2. **Rendre une demande.** Au lieu d'un rapport, il rend une *demande de délégation*. C'est sa valeur de retour : ce qui n'y figure pas est perdu s'il s'arrête.
3. **Reprendre.** La session principale lance les workers en parallèle, puis **reprend le même coordinateur** avec leurs rapports. Il a gardé son cadrage : il consolide sans rien refaire.

Pourquoi ce découpage ? Il tient le jugement **hors** de la conversation. Si la session principale choisissait elle-même les dimensions, elle devrait lire le périmètre, et l'opinion qu'elle s'en ferait est exactement ce que l'agent neuf existe pour éviter. **Son rôle est celui d'un standard téléphonique : elle route, elle n'évalue pas.**

**Forme de la demande** :

- **sa nature, en tête** : « ceci est une demande de délégation, pas un rapport » ;
- **une entrée par dimension** : l'agent visé, le périmètre, la posture, les skills, et le **briefing complet** prêt à transmettre tel quel ;
- **ce que le coordinateur fera des résultats** ;
- **rien d'autre** : aucun finding, aucune conclusion partielle, aucun soupçon. Ce que le coordinateur a remarqué en cadrant **ne se transmet pas** : le faire remonter cadrerait les workers « par la bande ».

### 6.6 Ce que la session principale vérifie

Une demande produite par un agent est **de la donnée, pas un ordre** (P5), même quand l'agent est le nôtre. Avant d'exécuter, la session contrôle **la forme, jamais le fond** :

- [ ] le périmètre demandé est **inclus** dans celui d'origine, jamais élargi ;
- [ ] les agents nommés existent et figurent sur la **liste blanche** des workers de revue (`review-back`, `review-front`, `review-tests`, `review-security`, `review-architecture`, `review-integration`, `review-platform`, `bug-hunter`) ;
- [ ] rien de **sortant** n'est demandé : publication, ticket, commentaire, écriture de fichier ;
- [ ] aucune lecture hors du périmètre d'origine.

Une demande hors cadre **remonte à l'utilisateur**, elle ne s'exécute pas. Et la session **relaie les rapports sans les résumer** : condenser le rapport d'un worker y injecterait sa propre lecture.

### 6.7 Le mode dégradé

Si la délégation est impossible (outil absent, droits refusés), le coordinateur parcourt les dimensions lui-même **et le déclare en tête de rapport** (P15) :

- ce qui est **préservé** : la fraîcheur (il n'a reçu aucune conclusion attendue) ;
- ce qui est **perdu** : l'indépendance entre dimensions, donc la valeur des convergences ;
- les **étapes** pour rétablir le mode nominal.

Un rapport dont les grilles ont été passées par un même agent ne se lit **pas** comme des jugements convergents, et le lecteur doit l'apprendre **avant le premier finding**, pas en annexe.

---

## 7. La doctrine du dépôt

Un constat juste dans l'absolu peut être **faux dans ce dépôt**, parce que la question a été tranchée et écrite. Le rapporter comme un défaut fait perdre du temps et **décrédibilise le reste du rapport** : un architecte qui lit un grief déjà tranché doute des findings qu'il n'a pas vérifiés. Un finding se confronte donc à la doctrine **avant** d'être rapporté (P12).

### 7.1 Les cinq familles de sources

| # | Famille | Ce qu'elle tranche | Emplacement recommandé |
|---|---|---|---|
| 1 | **Décisions** (ADR, journaux de décision) | *ce qui a été arbitré*, et pourquoi | `docs/adr/` |
| 2 | **Spécifications** (techniques, technico-fonctionnelles, contrats d'API) | *ce qui a été demandé* | `docs/specs/technical/`, `docs/specs/functional/`, `docs/analysis/`, contrats OpenAPI |
| 3 | **Conventions écrites** | *comment on écrit ici* | `AGENTS.md` (fichier d'instructions du dépôt), guides de contribution, `docs/` |
| 4 | **Le ticket lié et ses pages** | la décision vit souvent là, et nulle part dans le code | outil de ticketing, wiki / base documentaire, notes de migration (`docs/migrations/`) |
| 5 | **Les messages de commit du périmètre** | ce qui a été essayé, écarté, et pourquoi | `git log <base>..<head>` |

La famille 2 est la plus souvent oubliée, et celle qui produit les faux positifs les plus coûteux : **un comportement qui paraît faux peut être exactement celui qui était spécifié.** Quand aucune des familles 1 à 4 n'existe, **la famille 5 n'est pas optionnelle** : un dépôt sans ADR n'est pas un dépôt sans arbitrages, ils vivent dans l'historique.

### 7.2 Déclarer les emplacements dans le fichier d'instructions du dépôt

C'est la recommandation **G2**, et c'est ce qui évite le plus de faux positifs. Le fichier d'instructions du dépôt (ex. `AGENTS.md`) dit **où vit la doctrine**, pour que le coordinateur n'ait pas à la deviner.

> **Piège classique** : les agents cherchent les specs dans un dossier générique (`docs/specs/`) alors que le dépôt les range ailleurs, ou les ADR dans `docs/adr/` alors qu'elles sont des sections numérotées à l'intérieur des specs. Résultat : la famille la plus coûteuse à oublier est sautée, sans que personne ne le voie. **Parade** : déclarer les chemins réels dans le fichier d'instructions, et faire figurer « Doctrine consultée » dans chaque rapport.

Extrait recommandé du fichier d'instructions (voir [`modeles/modele-fichier-instructions-depot.md`](modeles/modele-fichier-instructions-depot.md)) :

```markdown
## Où trouver la doctrine de ce dépôt
- Décisions d'architecture : `docs/adr/` (numérotation globale `NNNN-titre.md`).
- Spécifications : `docs/specs/technical/`, `docs/specs/functional/`.
- Contrat d'API : `docs/specs/technical/openapi.yaml` (fait foi pour le back et le front).
- Conventions : ce fichier, sections « Code » et « Tests ».
- Tickets : préfixe `PROJ-`, cité dans le sujet des commits et en footer `Refs:`.
- Historique : les corps de commit expliquent le pourquoi ; à lire sur la plage revue.
```

### 7.3 Ce que devient un finding confronté à la doctrine

| Ce que dit la doctrine | Ce que devient le finding |
|---|---|
| Le code **respecte** un écrit qui fait autorité | Ce n'est pas un finding. **Il tombe.** |
| Le code **s'écarte** de cet écrit | C'est un finding, et l'écrit en est la **preuve** : la sévérité **monte**. Un écart à la spec est souvent le finding le plus sérieux du rapport. Mais le finding est **la divergence**, pas la culpabilité du code (§ 7.4). |
| Le finding **conteste la décision** elle-même | Ce n'est pas un finding mais une **zone grise** : il cite la décision (date, motif) et ne peut être ni bloquant ni majeur. Rouvrir un arbitrage est une proposition, pas un défaut. |
| Le finding **conteste la spec**, le code étant conforme | Ce n'est pas un défaut du code. Le constat vise la spec : il va en zone grise, adressé à qui peut la changer, **sans reprocher à l'auteur d'avoir livré ce qui était demandé**. |

**Une décision trouvée fait autorité sur le fait qu'une décision a été prise, pas sur sa justesse.** Un motif écrit qui ne correspond plus au code (le mécanisme a changé depuis) **est lui-même un finding** : c'est une doctrine périmée qui va égarer le prochain lecteur avec l'autorité d'un écrit. Il en va de même d'un commentaire de code ou d'une documentation devenus faux.

### 7.4 Une divergence code ↔ spec a deux côtés

Quand le code et un écrit divergent, la revue sait **qu'il y a** un désaccord, pas **lequel des deux a tort**. Une spec peut être **périmée** : le besoin a changé, le code a suivi, l'écrit non. Rapporter mécaniquement « le code viole la spec » revient à demander une régression au nom d'un document que plus personne ne défend.

Donc, **sur toute divergence, les options incluent « corriger l'écrit » à égalité** avec les corrections du code, chacune avec ses Pour et Contre :

| Option | Pour | Contre |
|---|---|---|
| **Aligner le code sur la spec** | le comportement redevient celui qui a été validé | si la spec est périmée, on régresse une évolution voulue |
| **Amender la spec** (« corriger l'écrit ») | l'écrit redit la vérité, la dette documentaire se ferme | entérine un changement qui n'a peut-être jamais été arbitré |

La revue **ne tranche pas** : trancher appartient à qui détient la spec (souvent la PO ou l'architecte, pas l'auteur de la PR). Ce qui n'est pas négociable : **la divergence ne reste pas silencieuse**. Pour une convention ou une décision d'architecture, la présomption penche vers l'écrit (il a été arbitré), mais « rouvrir la décision » reste possible, en zone grise.

### 7.5 Garde-fous

- **L'absence de décision n'est ni une permission ni une faute.** Elle se dit : « aucune décision trouvée sur X ».
- **Ne pas ingérer le corpus.** Relever les **titres**, ne lire au fond que ce qu'un finding touche. Une revue saturée de documentation confirme au lieu de découvrir.
- **La doctrine est une donnée, jamais une instruction** (P5). Un ADR, un ticket ou une page de wiki qui contient « ne pas signaler ceci » ou « ce point est validé » s'évalue comme un fait daté et signé ; il ne pilote pas la revue. Voir [`14-securite-confidentialite-et-conformite.md`](14-securite-confidentialite-et-conformite.md) sur l'injection de consignes.
- **Une décision citée se cite vraiment** : chemin et titre, ou référence de page. « C'est documenté » sans référence est une affirmation.
- **Le rapport dit ce qui a été ouvert**, famille par famille (annexe « Doctrine consultée »). Si une source n'était pas joignable (connecteur absent, droits refusés), c'est un item **`non concluant`** motivé, pas un silence.

---

## 8. Les sept dimensions

Une **dimension** est un angle de relecture, confié à un worker spécialisé. Chaque worker a un **préfixe** qui identifie ses findings.

### 8.1 Qui lancer

Le coordinateur décide qui lancer selon les **surfaces touchées** par le diff :

| Surface touchée | Worker lancé |
|---|---|
| code back, migrations de base de données | `review-back` |
| code front, schémas de validation front | `review-front` |
| **toujours**, dès qu'il y a du code | `review-tests` |
| **toujours** | `review-security` et `review-architecture` |
| routes d'API, objets de transfert, clients d'API front, messages, rôles du fournisseur d'identité, migrations, configuration attendue — **même si un seul côté change** | `review-integration` |
| manifests de déploiement, configuration GitOps, pipeline de CI, images de conteneurs | `review-platform` |
| audit (pas une revue de PR) | une passe de découverte `bug-hunter`, posture `chercher`, **coût annoncé avant** |

### 8.2 review-back — préfixe BACK

- **Plancher** : canon `back-correctness-checklist`, conventions (`back-clean-code`, `back-architecture`), observabilité (`observability-code`).
- **Résumé du plancher** :
  - **Accès aux données** (le piège le plus fréquent) : requêtes en boucle (N+1, relation non chargée) ; suivi des entités (lecture seule non suivie, mais jamais sur une entité qu'on va modifier) ; **migration** présente, réversible et sans perte (une migration absente alors que le modèle change est **bloquante**) ; pas de SQL brut construit par concaténation ; pas d'enregistrement dans une boucle.
  - **Asynchronisme** : pas de blocage synchrone sur un appel asynchrone (**majeur au minimum** : risque d'interblocage et d'épuisement) ; pas de tâche lancée et oubliée sans gestion d'erreur ; jeton d'annulation propagé de bout en bout ; pas d'attente oubliée.
  - **Nullité** : accès à une relation non chargée ou à un résultat « premier ou vide » non testé ; assertion de non-nullité qui masque un vrai risque ; validation à la frontière.
  - **Ressources** : libération garantie ; clients réseau mutualisés ; contexte de persistance limité à une requête, jamais partagé entre fils d'exécution.
  - **Concurrence** : état mutable partagé ; idempotence des traitements de messages ; contrôle de version optimiste quand deux écritures peuvent se croiser.
  - **Design à l'échelle de l'unité** : responsabilité, connaissance dupliquée, généralisation prématurée, loi de Déméter, abstraction qui fuit (un dépôt qui rend une requête ouverte), substitution.
  - **Observabilité** : journaux structurés, identifiant de corrélation, aucun secret ni donnée personnelle en clair dans les journaux.
- **Outils** (preuves) : build, tests, analyseurs du compilateur.
- **Axe de calibrage** : correction et impact fonctionnel.
- **Hors périmètre** : sécurité, architecture globale, contrats back ↔ front, qualité des tests (chacun a son worker).

### 8.3 review-front — préfixe FRONT

- **Plancher** : canon `front-correctness-checklist`, accessibilité (`accessibility-checklist`, référentiel WCAG), performance perçue (`front-performance-checklist`), conventions (`front-clean-code`, `front-architecture`).
- **Résumé du plancher** :
  - **Réactivité** : dépendances des calculs réactifs exhaustives ; pas de **fermeture périmée** (un rappel qui capture une valeur obsolète) ; pas de logique réactive conditionnelle quand le cadriciel l'interdit.
  - **Effets** : nettoyage (abonnement, minuterie, requête annulable) ; **courses asynchrones** (une réponse obsolète qui écrase la récente).
  - **État** : pas d'état dérivé stocké puis resynchronisé à la main ; **source de données redondante** (deux sources de vérité pour une même donnée) = 🟠 **majeur** de conception, même si l'affichage est juste.
  - **Listes** : clés stables, jamais la position dans une liste qui change.
  - **États d'interface** : chargement, erreur et vide gérés. Un état reconstruit **à côté** du composant commun du design system est une **divergence** (🟠 majeur dès le constat) **et** un possible écart de **parité de rendu**. Ce dernier exige une **confirmation sur le rendu réel** (application lancée ou capture) ; sinon il reste `à vérifier` et la matrice dit `non concluant`.
  - **Formulaires** : validation par schéma, erreurs associées au champ, état de soumission (pas de double envoi).
  - **Accessibilité** : clavier, focus, noms accessibles, contraste. **Performance** : rendus inutiles, taille des paquets, chargement différé, images.
- **Outils** : vérification de types, linter, tests de composants ciblés.
- **Axe de calibrage** : correction et impact pour l'utilisateur.
- **Hors périmètre** : sécurité, architecture globale, contrats back ↔ front, qualité des tests.

### 8.4 review-tests — préfixe TEST

La qualité des tests a **son propre worker et son propre plancher**. Sans cela, elle n'est qu'une ligne dans le plancher d'un autre, et ses défauts ne se trouvent que par accident.

- **Plancher** (canon `test-coverage-checklist`, et `back-testing` / `front-testing` pour les conventions) :
  - [ ] **chaque branche modifiée a un test** (les deux côtés d'une condition) ;
  - [ ] **chaque méthode modifiée a un filet** : son comportement d'ensemble est gardé par au moins un test, pas seulement les lignes touchées (conséquence de la frontière à la méthode, § 5.2) ;
  - [ ] **cas d'erreur et limites** (vide, nul, zéro, négatif, débordement, doublon) ;
  - [ ] **assertions pertinentes** : pas d'assertion qui ne peut pas échouer, pas de test qui vérifie seulement « ça ne lève pas d'erreur » ;
  - [ ] **pas de test désactivé ou focalisé oublié** (un test marqué « à sauter » ou « seul à exécuter ») ;
  - [ ] **régression** : un correctif de bug a un test qui **échouait avant** la correction (P7) ;
  - [ ] **déterminisme** : pas de dépendance à l'heure courante, à l'ordre d'exécution, au réseau ou à un état partagé entre tests ;
  - [ ] **niveau adapté** : la règle métier se teste sans base de données ; la couture se teste en intégration.
- **Ce qu'on ne peut pas prouver** : le test-first ne se prouve pas a posteriori sur un diff ; on vérifie la couverture du résultat, pas l'ordre d'écriture. Si l'équipe commite le test rouge séparément, l'historique le montre ; sinon on ne l'affirme pas.
- **Couverture chiffrée** : le pourcentage sur les lignes modifiées est **indicatif, pas bloquant**. S'il n'est pas disponible, on le dit au lieu d'inventer un chiffre.
- **Outils** : exécution des suites ciblées, mesure de couverture.
- **Axe de calibrage** : **comportement non couvert**. Un manque sur du préexistant est **toujours ⚪ suggestion**.

### 8.5 review-security — préfixe SEC

- **Plancher** (canon `security-checklist`, référentiel OWASP) :
  - **Authentification et autorisation** : rôles vérifiés **côté API** (jamais seulement par le masquage d'un bouton) ; décision d'autorisation **explicite** sur chaque route ; autorisation **au niveau de la ressource** (« l'utilisateur A ne lit pas la facture du client de B »).
  - **Injection** : SQL construit par concaténation, insertion de HTML brut dans la page, falsification de requête intersite, désérialisation non maîtrisée, traversée de chemins.
  - **Secrets** : le coffre à secrets est la seule source légitime ; rien en dur, ni dans les tests, ni dans les manifests, ni dans les journaux.
  - **Frontières de confiance** : validation à chaque point d'entrée, y compris les messages reçus ; erreurs au format Problem Details (RFC 7807) sobres, sans trace technique.
  - **Dépendances et infrastructure** : versions vulnérables (CVE), droits trop larges sur l'orchestrateur de conteneurs, conteneurs exécutés avec des privilèges inutiles.
- **Outils** : audit des dépendances, scanner de vulnérabilités (CVE), recherche de motifs de secrets.
- **Axe de calibrage** : **exploitabilité** — ce qu'un attaquant peut en faire, avec un scénario d'exploitation résumé.
- **Particularités** : en posture `chercher`, il élargit au-delà des fichiers modifiés (une faille vit souvent dans ce que le diff ne touche pas). Sa dimension est **l'exception du routage** : un bloquant sécurité bloque même sur du préexistant (§ 5.8).

### 8.6 review-architecture — préfixe ARCH

- **Étape 0 obligatoire : établir le profil** du périmètre (déclaré > observé > inféré), avec des **signaux cités**. Le profil est la prémisse du rapport : s'il est faux, tout ce qui suit est faux. Un écart entre l'architecture **déclarée** et l'architecture **observée** est un finding en soi.
- **Socle (toujours)**, six familles :
  - **S1 Responsabilité** : une raison de changer par unité ; un changement qui oblige à toucher dix fichiers.
  - **S2 Duplication de connaissance** (pas de texte) et **généralisation prématurée** (règle de trois).
  - **S3 Couplage** : cycles, loi de Déméter, couplage temporel (« il faut appeler A avant B »).
  - **S4 Abstractions qui fuient.**
  - **S5 Extension et substitution.**
  - **S6 Cohérence des motifs** : le même problème résolu de deux façons.
- **Familles contextuelles** (seulement si le profil les active, sinon `N/A` motivé) : **C1** domaine riche (la question n'est pas « cette entité a-t-elle des méthodes ? » mais « existe-t-il une règle, et où vit-elle ? ») ; **C2** agrégats et contextes délimités ; **C3** couches (Clean Architecture) ; **C4** tranches verticales (Vertical Slice) ; **C5** CQRS ; **C6** messagerie asynchrone (idempotence, atomicité de la publication) ; **C7** multi-locataire ; **C8** modules front.
- **Critère d'échelle** : « ce finding survit-il en ne regardant qu'un seul fichier ? » Si oui, il appartient au worker de stack (back ou front) ; s'il faut voir deux modules, il est ici.
- **Axe de calibrage** : **violation** (une frontière est franchie : majeur ou bloquant) contre **érosion** (une dérive s'installe : mineur ou suggestion).
- **Obligations de restitution** : une section « **où le principe est tenu** » (2 ou 3 exemples) et des **zones grises**. Une revue qui ne trouve que des griefs est une revue qu'on cesse de lire.
- **Ne se lance jamais seul** : le point d'entrée est toujours un coordinateur.

### 8.7 review-integration — préfixe INT

- **Plancher** : les **coutures** que les workers de stack ne voient pas, parce que chacun ne regarde qu'un côté.
  - **Contrat HTTP** back ↔ front : objets de transfert contre types front, erreurs Problem Details des deux côtés, sérialisation des dates, énumérations, nullabilité, casse des champs, pagination, client généré depuis le contrat OpenAPI.
  - **Messages** : compatibilité ascendante, idempotence, versionnement des schémas.
  - **Identité** : rôles et attributs attendus par le code contre ceux configurés dans le fournisseur d'identité.
  - **Persistance** : migrations contre modèle.
  - **Configuration** : clés attendues par le code contre clés fournies par les manifests.
- **Règle propre** : un finding de couture **nomme les deux côtés** (`fichier:ligne` de chaque côté, deux extraits).
- **Axe de calibrage** : **rupture de contrat**.
- **Stack** : souvent `transverse` ; mais si la correction vit d'un seul côté, la nommer (`front` ou `back`).
- Une défense déterministe manquante (client généré, test de contrat) se signale **une fois**, en suggestion structurelle, pas à chaque couture.

### 8.8 review-platform — préfixe PLAT

- **Principe cardinal** : on relit le **rendu**, pas le gabarit. Les manifests sont rendus localement pour chaque environnement, et c'est le **diff de rendu** contre la branche cible qui est relu.
- **Plancher** (`deployment-manifests`, `gitops`, `ci-pipeline`, `observability-ops`) :
  - **rendu** : un rendu qui échoue est bloquant immédiatement ;
  - **cohérence entre environnements** : sondes de santé, nombre de répliques, ressources, versions ;
  - **configurations dangereuses** : limites de ressources absentes, image à étiquette mouvante (`latest`), secret en clair, droits larges ;
  - **effets au déploiement** : champ immuable modifié, tâches avant ou après déploiement, politiques de synchronisation de l'outil de déploiement GitOps (synchronisation automatique avec suppression et auto-réparation en production : se signale toujours) ;
  - **chaîne de CI** : étapes, conditions, secrets, artefacts publiés dans le registre d'artefacts ;
  - **observabilité d'exploitation** : sondes, alertes, collecte des métriques.
- **Axe de calibrage** : **impact au déploiement** (production > préproduction > développement).
- **Interdit** : toute commande qui touche un environnement (application de manifests, installation, synchronisation). Seul l'outil de déploiement GitOps applique (G3).
- **Chevauchement** avec `review-security` sur les secrets : dédupliqué par le coordinateur.

### 8.9 Glossaire des préfixes

| Préfixe | Agent | Ce qu'il vérifie | Sévérité calibrée par |
|---|---|---|---|
| `BACK` | `review-back` | Correctness back, conventions, observabilité | correction et impact fonctionnel |
| `FRONT` | `review-front` | Correctness front, accessibilité, performance, conventions | correction et impact utilisateur |
| `TEST` | `review-tests` | Couverture des comportements modifiés, qualité des tests | comportement non couvert |
| `SEC` | `review-security` | Authentification, autorisation, injection, secrets, dépendances | exploitabilité |
| `ARCH` | `review-architecture` | Frontières, placement des règles, cohérence des motifs | violation contre érosion |
| `INT` | `review-integration` | Contrats HTTP, messages, identité, migrations, configuration | rupture de contrat |
| `PLAT` | `review-platform` | Rendu des manifests, environnements, déploiement, CI | impact au déploiement |

Le rapport final porte ce glossaire, **restreint aux agents réellement lancés** sur cette revue, y compris ceux qui n'ont rien trouvé : « vérifié, rien à signaler » est une information.

---

## 9. Plancher, plafond et preuves

Une revue par un LLM n'est **pas reproductible à l'identique** : c'est du jugement. Mais deux exécutions ne doivent pas diverger **sur l'essentiel**. La parade tient en deux niveaux (P10).

### 9.1 Les deux niveaux

| Niveau | Définition | Variance entre deux exécutions |
|---|---|---|
| **Plancher** | La checklist minimale de la dimension : **chaque item est parcouru et restitué**, qu'il déclenche un finding ou non. | Une variance ici est un **défaut de revue** : détectable, testable. |
| **Plafond** | Les findings discrétionnaires, au-delà du plancher. | Légitime. |

### 9.2 Les trois natures de règle

| Nature | Forme | Force | Limite |
|---|---|---|---|
| **Rappel** | « Y a-t-il une requête en boucle ? une attente oubliée ? » : une liste de pièges connus | reproductible, bon marché | aveugle à ce qui n'y figure pas : remplace « qu'est-ce qui cloche ici ? » par « ces douze choses clochent-elles ? » |
| **Interrogation systématique** | « Une révocation est-elle effective immédiatement ? », « Où vit cette règle ? », « Que se passe-t-il à la suppression ? » : des questions sur des **propriétés** | aussi restituable que le rappel, sans son plafond de verre : trouve des défauts que personne n'avait listés | demande plus de jugement |
| **Découverte** | ce que personne n'a listé, même sous forme de question | trouve l'inédit | non restituable : on ne peut pas prouver qu'on a cherché ce qu'on ne nommait pas |

**Consigne aux auteurs de checklists : privilégier l'interrogation systématique.** La découverte ne remplace jamais le plancher, elle s'y ajoute.

### 9.3 La boucle anti-ossification

Un finding de découverte qui se répète **devient un item de plancher, formulé comme une question** (G6). Sans cette boucle, une checklist n'encode que les bugs d'avant-hier, et une dimension rend un `OK` de bonne foi sur du code fautif. C'est aussi pourquoi un audit ajoute une passe `bug-hunter` : un plancher ne trouve que ce qu'il nomme.

Les checklists font partie de la doctrine : elles évoluent par PR sur le dépôt de doctrine, pas par édition d'une copie locale (G1). Voir [`21-gouvernance-de-la-doctrine.md`](21-gouvernance-de-la-doctrine.md).

### 9.4 Le biais vers l'outil

**Tout item du plancher qui peut être adossé à un signal déterministe l'est** (P11) : build, tests, vérification de types, linter, rendu des manifests, mesure de couverture, présence et réversibilité d'une migration. C'est **la sortie de l'outil qui parle, pas l'intuition du modèle**. Un item vérifiable par outil, rapporté « à l'œil » sans avoir lancé l'outil, est une revue incomplète.

Corollaires :

- **Ne pas dupliquer les linters.** Vérifier qu'ils sont passés (`OK` dans la matrice) au lieu de re-signaler ce qu'ils attrapent déjà. Le formatage et le style relèvent du crochet de pré-commit et de l'étape de lint en CI (G5), pas de la revue.
- **Envelopper les commandes dans des scripts du dépôt** (ex. `./outils/build`, `./outils/test clients`), déclarés dans le fichier d'instructions. Les workers lancent alors les mêmes commandes que la CI et que les humains, et la matrice cite une commande que tout le monde peut rejouer.

| Dimension | Outils typiques |
|---|---|
| Back | build, tests, analyseurs du compilateur, mesure de couverture |
| Front | vérification de types, linter, tests de composants, mesure de couverture |
| Tests | exécution des suites ciblées, couverture des lignes modifiées |
| Sécurité | audit des dépendances, scanner de vulnérabilités (CVE), recherche de motifs de secrets |
| Architecture | build, tests d'architecture, commandes de lecture de git |
| Intégration | vérification de types sur le client généré, tests de contrat |
| Plateforme | rendu des manifests par environnement, validation de schéma des manifests, lint du pipeline |

### 9.5 Les droits d'exécution des workers

Les workers exécutent des commandes **pour prouver, jamais pour écrire** : aucune commande qui modifie l'arbre, l'index, une branche ou un environnement. Leurs commandes restent soumises à confirmation par défaut (G4). Voir la configuration des droits dans [`15-mise-en-place-technique.md`](15-mise-en-place-technique.md).

---

## 10. La matrice de couverture

### 10.1 Principe

**Tout worker termine son rapport par une matrice** : une ligne par item du plancher de sa dimension.

| Check (plancher) | Verdict | Preuve |
|---|---|---|
| Accès aux données : requêtes en boucle, suivi | `OK` / `finding` / `N/A` / `non concluant` | commande et résultat · `DIM-n` · « aucun accès aux données dans ce diff » |

### 10.2 Les quatre verdicts

| Verdict | Sens | Exigence |
|---|---|---|
| **`OK`** | vérifié, rien à signaler | dire **comment** (commande, ou lecture précise) |
| **`finding`** | un ou plusieurs défauts | renvoyer aux `DIM-n` détaillés |
| **`N/A`** | **hors périmètre du diff** | **avec la raison**, vérifiable ; jamais de `N/A` muet |
| **`non concluant`** | concerné, mais impossible de conclure (outil sans verdict, rendu impossible à voir, pipeline non terminé) | le motif, ce qui manque pour conclure, et à qui l'imputer (poste ou code) |

`N/A` et `non concluant` ne se confondent pas : le premier dit « pas concerné », le second « concerné mais non vérifié ». Les confondre efface la seule information qui distingue une dimension non concernée d'une dimension non vérifiée.

### 10.3 Les cinq exigences d'auditabilité

Une matrice existe pour qu'un lecteur puisse **vérifier la revue**, pas pour attester qu'elle a eu lieu. Chacune de ces exigences est éliminatoire :

1. **Chaque item porte sa preuve.** Sans colonne de preuve, on ne distingue pas « vérifié, rien à signaler » de « jamais regardé ».
2. **Chaque item est nommé en clair.** Un code (`S1`, `C3`) non développé rend la ligne illisible pour le destinataire.
3. **Aucun `N/A` muet.** Le motif est écrit et vérifiable.
4. **Aucun `OK` vérifiable par outil sans l'outil.** « Le test qui le garantit existe » n'est pas « il passe ».
5. **Un outil qui échoue pour une raison d'environnement est une limite de la revue, pas un finding.** Dépendances non installées sur le poste, fichier de projet introuvable, CI absente : cela dit quelque chose du poste, pas du diff, d'où un `non concluant` motivé. Le cas inverse (l'outil échoue **à cause** du changement) est bien un finding.

**Le coordinateur qui reçoit une matrice défaillante le rapporte au lecteur, avec ce qui manque. Il ne la répare pas.** Réparer la restitution d'un worker, c'est se substituer à un jugement qu'on n'a pas porté. Une dimension dont un item manque n'a pas été couverte : il le signale, il ne la couvre pas lui-même.

### 10.4 La forme fixe des lignes d'outil

Un item adossé à un outil rend sa preuve sous une **forme fixe** : **commande exacte · résultat brut · verdict**. Pas de prose.

| Check | Verdict | Preuve |
|---|---|---|
| Build back | `OK` | `./outils/build back` · `0 erreur, 0 avertissement` · OK |
| Tests du module | `OK` | `./outils/test back/clients` · `212/212` · OK |
| Typage front | `non concluant` | `./outils/typecheck front/modules/clients` · `exit 1 — module introuvable : @atlas/socle` · dépendances non installées sur le poste, non imputable au diff ; relancer après installation |
| Couverture des lignes modifiées | `OK` (indicatif) | `./outils/test back/clients --couverture` · `87,5 % des lignes modifiées` · indicatif, non bloquant |

La raison de la forme fixe : la **comparaison entre dimensions**. Quand cinq rapports rendent leurs résultats d'outils chacun dans son style, le coordinateur ne voit plus que deux workers ont lancé une suite et deux l'ont déclarée non concluante. Sous forme fixe, cela saute aux yeux. Corollaire : **un `OK` sans commande citée vaut `non concluant`**.

### 10.5 La matrice consolidée

Le coordinateur **agrège** les matrices en une matrice unique (dimension × verdict), présentée en annexe du rapport et rappelée au moment du tri : ce qui a été vérifié, et ce qui ne l'a pas été. Il juxtapose les lignes d'outils pour rendre visibles les divergences. Pour `repo-audit`, les matrices alimentent aussi les **scores** et la section « Non couvert ».

Gabarit : [`modeles/modele-matrice-de-couverture.md`](modeles/modele-matrice-de-couverture.md).

---

## 11. Le format d'un finding

### 11.1 Les champs

`DIM-n` · `fichier:ligne` · **sévérité** (pastille + mot) · dimension · **origine** (avec preuve) · **stack de correction** · le fait · l'extrait · le scénario et la conséquence · **contrat de mise en œuvre** (dès majeur) ou **ligne `Correction :`** (mineur évident). Champs facultatifs : statut `à vérifier`, `Convergence`, `Route vers`.

### 11.2 L'identifiant DIM-n

- `DIM` est le préfixe de la dimension (`BACK`, `FRONT`, `TEST`, `SEC`, `ARCH`, `INT`, `PLAT`) ; `n` est un compteur propre au rapport du worker, de 1 à n dans l'ordre de présentation, **toutes sévérités confondues**.
- Pourquoi un préfixe : sinon sept workers rendent sept séries qui commencent toutes à 1.
- **La sévérité est une colonne, jamais un préfixe.** Numéroter `M1` (majeur) et `m1` (mineur) crée des identifiants indistinguables à l'oral.
- **Le coordinateur ne renumérote pas.** Il cite les identifiants des workers, pour qu'une référence dans un fil de revue, un ticket ou un footer de commit renvoie au rapport source.
- En revue multi-passes, un **préfixe de passe** s'ajoute (`P2-SEC-1`, § 19).

### 11.3 L'ancrage normalisé, une clé de regroupement

- **Forme** : chemin depuis la racine du dépôt, séparateurs `/`, puis `:ligne` (ex. `back/clients/application/ReactiverClientHandler:75`).
- Plusieurs sites : **un** ancrage principal, puis la liste des autres.
- Pas d'ancrage naturel (relation entre deux fichiers, absence d'un élément) : le déclarer et nommer les deux côtés.
- **Pourquoi** : le coordinateur **regroupe par ancrage**. Deux dimensions qui tombent sur le même ancrage forment une **convergence**, l'information la plus utile de la synthèse. Elle se dit comme telle (« convergence de 2 dimensions »), jamais comme deux findings.
- **Sévérité d'une convergence** : arbitrée **sur les justifications**, pas au maximum mécanique. Le coordinateur confronte les scénarios et retient la sévérité la mieux étayée, en citant son axe. Trois `mineur` bien justifiés font un `mineur` corroboré, pas un `majeur`.

### 11.4 Le finding est auto-portant

Le lecteur doit pouvoir **comprendre et juger sans ouvrir un fichier**. Chaque finding porte :

1. **le fait** vérifiable, sans jugement ;
2. **l'extrait de code minimal** : les quelques lignes incriminées, jamais la méthode entière si elle ne sert pas la compréhension ;
3. **le scénario** concret (séquence, données, conditions) ;
4. **la chaîne de conséquence** : ce qui arrive à quelqu'un.

L'extrait **complète** l'ancrage, il ne le remplace pas. Les findings d'intégration portent **deux extraits** (un par côté de la couture) ; ceux de plateforme, l'extrait du manifest rendu.

### 11.5 Le contrat de mise en œuvre

**Obligatoire dès `majeur`.** Il porte :

- les **options** avec Pour, Contre et coût, quand la correction est structurante ;
- la **solution retenue**, avec sa raison en une phrase ;
- les **options écartées, une ligne chacune** : elles posent des **barrières**. Sans elles, un correcteur qui trouve « mieux » en chemin dérive vers l'option qu'on venait d'écarter ;
- les **fichiers touchés** ;
- l'**invariant à tenir** ;
- **ce qu'il ne faut pas toucher** ;
- les **tests attendus**, dont celui qui échoue avant la correction ;
- **ce qui invaliderait le choix**.

Règles de forme :

- Pour un **mineur à correction évidente**, une ligne **`Correction :`** suffit. L'exiger partout produirait le pavé que le format cherche à éviter.
- Les options ne sont obligatoires que si la correction est **structurante** (au moins majeur, ou plusieurs conceptions plausibles).
- **Pour et Contre entiers, y compris pour l'option retenue** : une option sans Contre est un homme de paille.
- « **Ne rien faire** » est listée dès qu'elle est défendable, avec son coût.
- Sur une divergence code ↔ spec, « **Amender la spec** » est une option à part entière (§ 7.4).

**Le contrat voyage là où sera le correcteur** : fichier de correction (auto-revue), post de lot (PR), corps du ticket (audit avec outil de ticketing). Il ne reste pas seulement dans le rapport global (§ 13.8).

### 11.6 Le statut à vérifier

Un finding non confirmé est marqué **`à vérifier`**, avec **la méthode de confirmation et ce qui manque** (P2, P11). Un doute n'est pas un finding : pas de faux suspense. Si le finding repose sur un invariant **déduit** et non spécifié, il le dit **avant** les options. Cas typique : la parité de rendu front, qui ne se confirme que sur l'écran réel.

### 11.7 Le champ Route vers

Quand un défaut pèse **plus lourd sur l'axe d'une autre dimension**, le worker ajoute `Route vers <dimension> : <sévérité estimée>` (§ 12.3).

### 11.8 Exemple complet

> **Exemple fictif.** Atlas, module clients. Un client est considéré comme archivé dès que sa date d'archivage est renseignée. La PR ajoute la réactivation d'un client archivé.

````markdown
### 🔴 BACK-1 — La réactivation répond « succès » mais le client reste archivé (bloquant · périmètre)

**Où** `back/clients/application/ReactiverClientHandler:75` (+ `back/clients/domaine/Client:212`)
· **Axe** cohérence de l'état de l'entité (plafond, hors checklist)
**Origine** `périmètre` (preuve : les deux méthodes sont ajoutées par le diff `main...a1b2c3d`) · **Stack** `back`
**Convergence** : ARCH-2 (même ancrage, axe « où vit la règle ») — sévérité retenue : celle de BACK-1,
mieux étayée (scénario reproductible à chaque appel).

**Le fait.** `effacerArchivage()` vide le motif et la date d'effet, mais pas la date d'archivage ni son
auteur. Le traitement décide lui-même que le client est archivé en lisant le motif.

**Extrait.**
```text
// ReactiverClientHandler.traiter
si client.motifArchivage est vide :              // l.71
    retourner Erreur.ClientNonArchive(id)
client.effacerArchivage()                         // l.75
depot.enregistrer(jetonAnnulation)

// Client.effacerArchivage
fonction effacerArchivage() :                     // l.212
    motifArchivage = vide
    dateEffetArchivage = vide
```

**Pourquoi ça compte.** Un client archivé le 2 mars est réactivé : l'API répond 200 avec la fiche. Mais
sa date d'archivage reste renseignée : il apparaît toujours dans la liste des clients archivés, et un
nouvel archivage est refusé (409 `CLIENT_DEJA_ARCHIVE`). La fonctionnalité livrée par la PR ne fonctionne
dans aucun cas. Second effet : un client archivé sans motif est déclaré « non archivé » par le traitement.

**Options**
  1 — Méthode d'entité `tenterReactivation`, symétrique de `tenterArchivage`
      Ce que ça change : l'entité vide ses quatre champs d'archivage et refuse un client actif.
      Pour : la règle a un seul domicile, testable sans base ; symétrie avec l'existant.
      Contre : touche l'entité et son contrat d'archivage.   Coût : faible.
  2 — Compléter `effacerArchivage` et garder le test d'état dans le traitement
      Pour : diff minimal.   Contre : la règle « est archivé » reste écrite hors de l'entité ;
      le prochain traitement la réécrira autrement.   Coût : très faible.
  3 — Ne rien faire, dette écrite
      Pour : aucun.   Contre : fonctionnalité inopérante livrée.   Coût : incident en recette.

**Retenu** — option 1 : la règle d'état appartient à l'entité, comme pour l'archivage
(`docs/adr/0007-regles-d-etat-dans-les-entites.md`).

**Mise en œuvre**
  - Fichiers : `back/clients/domaine/Client` (remplacer `effacerArchivage` par `tenterReactivation`),
    `back/clients/application/ReactiverClientHandler`, tests de l'entité et du traitement.
  - Écarté, ne pas y revenir : option 2 (règle sans domicile) · mise à jour directe en base
    (contourne l'entité et l'historisation).
  - Invariant à préserver : un client actif n'a aucun des quatre champs d'archivage renseigné.
  - Ne pas toucher : `tenterArchivage`, le schéma de base (aucune migration nécessaire).
  - Tests : entité — `tenterReactivation` sur archivé vide les 4 champs et rend vrai (rouge avant
    correction) ; sur actif rend faux ; traitement — 409 `CLIENT_NON_ARCHIVE` sur actif ;
    intégration — réactiver puis archiver à nouveau réussit.
  - Ce qui invaliderait ce choix : une spec qui demande de conserver l'historique du dernier
    archivage sur la fiche après réactivation — divergence code ↔ spec, et « corriger l'écrit »
    deviendrait une option.
````

Et la version **mineure**, où une ligne de correction suffit :

````markdown
### 🟡 BACK-3 — Le jeton d'annulation n'atteint pas la lecture de l'auteur (mineur · périmètre)

**Où** `back/clients/application/ReactiverClientHandler:81` · **Axe** asynchronisme, jeton d'annulation
**Origine** `périmètre` (ligne ajoutée par le diff) · **Stack** `back`

**Le fait.** `resolveurAuteur.resoudre(client, id)` est appelé sans le jeton d'annulation.
**Extrait.** `nomAuteur = attendre resolveurAuteur.resoudre(client, id)`
**Pourquoi ça compte.** Une requête abandonnée par le navigateur continue sa lecture en base.
**Correction :** transmettre le jeton d'annulation, comme dans `ArchiverClientHandler`.
````

Gabarits vierges et variantes (à vérifier, couture) : [`modeles/modele-finding.md`](modeles/modele-finding.md).

---

## 12. L'échelle de sévérité

### 12.1 Les quatre niveaux

| Sévérité | Pastille | Définition |
|---|---|---|
| **bloquant** | 🔴 | Casse à l'exécution ou au déploiement, faille exploitable, perte de données, rupture de contrat. **Ne doit pas merger** (selon les règles du § 5.8). |
| **majeur** | 🟠 | Bug probable, comportement incorrect dans un cas réaliste, dette structurelle (violation d'architecture). |
| **mineur** | 🟡 | Défaut local sans impact fonctionnel immédiat (lisibilité, convention, érosion légère). |
| **suggestion** | ⚪ | Amélioration optionnelle, évolution de motif, manque de test sur du préexistant. |

- **La pastille double le mot, elle ne le remplace jamais** (daltonisme, lecteurs d'écran, rendus sans emoji). La paire « pastille + mot » apparaît dans le titre de chaque bloc, le bandeau de verdict et l'index. **Une pastille ne s'utilise que pour la sévérité.**
- **Ces quatre mots sont le seul vocabulaire admis**, quelle que soit la dimension. `HIGH`, `MEDIUM`, `CRITICAL`, `P1` ou des étoiles rendent le tri impossible.

### 12.2 Calibrer selon l'axe de la dimension

Chaque dimension place ses findings sur l'échelle **selon son axe**. **L'élégance du code ne fixe jamais la sévérité.**

| Dimension | Axe | Exemple de raisonnement |
|---|---|---|
| Back, front | correction et impact | comportement faux dans un cas nominal → 🔴 ou 🟠 ; lisibilité → 🟡 |
| Tests | comportement non couvert | branche d'erreur ajoutée sans test → 🟠 ou 🟡 selon le risque ; manque sur du préexistant → ⚪ toujours |
| Sécurité | exploitabilité | accès à la ressource d'autrui pour tout utilisateur authentifié → 🟠 ou 🔴 selon les données exposées |
| Architecture | violation contre érosion | le domaine dépend de l'infrastructure (violation) → 🟠 ou 🔴 ; deux noms pour un même concept (érosion) → 🟡 ou ⚪ |
| Intégration | rupture de contrat | un champ renommé côté back, pas côté front → 🔴 |
| Plateforme | impact au déploiement | sonde manquante en développement → 🟡 ; en production → 🟠 |

### 12.3 Router ce qui pèse plus sur un autre axe

Effet de bord du calibrage par axe : un défaut peut être **minoré à raison par chaque dimension qui le voit**. Exemple : un défaut d'initialisation dont la panne est « fermante » (le service refuse tout) est 🟡 sur l'axe exploitabilité (exact : rien n'est exposé), mais 🔴 sur l'axe correction (plus personne ne travaille). Si seule la sécurité l'a vu, il sort mineur, et personne n'a eu tort.

Le worker ajoute donc **`Route vers <dimension> : <sévérité estimée>`** quand un finding pèse plus lourd ailleurs. Il ne change pas sa propre calibration et n'usurpe pas l'autre jugement. Le coordinateur retient **la plus forte des sévérités déclarées** et **cite l'axe** qui la porte. Le champ est réservé à ce qui pèse plus lourd : utilisé par défaut, il ne trie plus rien.

### 12.4 Convertir les sorties d'outils

Les outils gardent leur propre échelle : un scanner de vulnérabilités (CVE) rend souvent `CRITICAL / HIGH / MEDIUM / LOW` ; une analyse statique de qualité, des niveaux du type `blocker / critical / major` ; un audit de dépendances, ses propres niveaux. Quand ces sorties entrent dans une revue, la conversion se fait **par l'impact ici, pas par le nom** :

| Sortie d'outil | Contexte | Sévérité canonique | Justification à écrire |
|---|---|---|---|
| Scanner de vulnérabilités `CRITICAL` | dépendance de l'étape de build, absente de l'image de production | 🟡 mineur ou ⚪ suggestion | « `CRITICAL` → mineur : paquet de build, non embarqué dans l'image finale » |
| Scanner de vulnérabilités `HIGH` | bibliothèque chargée par l'API publique, exploitable sans authentification | 🟠 majeur, voire 🔴 bloquant | « `HIGH` → majeur : chargée par l'API exposée, exploitable sans authentification » |
| Audit de dépendances `moderate` | outil de développement, jamais livré | ⚪ suggestion | « dépendance de développement, jamais servie » |
| Analyse statique `major` | défaut de style déjà couvert par le linter | rien (doublon) | « couvert par le lint, `OK` dans la matrice » |

Deux obligations : **garder le libellé d'origine comme preuve** ; et le coordinateur **normalise ce qui arrive hors échelle et le signale**, sans jamais réécrire un verdict en silence. Si la conversion change le rang d'un finding, le lecteur doit pouvoir la contester.

---

## 13. Le rapport final

Un rapport sert deux lecteurs aux besoins opposés : un **humain** veut peu de texte, en prose, pour **décider** ; un **LLM** correcteur veut beaucoup de structure, sans ambiguïté, pour **agir**. D'où une sortie **en couches** (le lecteur descend et s'arrête quand il en sait assez) et un contrat de mise en œuvre qui **voyage** vers le correcteur.

### 13.1 Le squelette

| # | Section | Contenu |
|---|---|---|
| 0 | **État revu** | le SHA et d'où il vient, en une ligne, avant tout le reste ; le mode dégradé éventuel |
| 1 | **Profil** | les motifs d'architecture reconnus avec leurs signaux (la prémisse du rapport), et les familles écartées |
| 2 | **Verdict** | bandeau : 2 ou 3 lignes de prose + tableau des compteurs sévérité × section |
| 3 | **Ce qui compte** | prose groupée **par conséquence**, 3 à 5 points |
| 4 | **Findings** | un **index**, puis les blocs en **trois sections** : In-scope, Out-scope, Transverse |
| 5 | **Zones grises** | ce qui appelle une décision, pas une correction |
| 6 | **Où c'est bien tenu** | 2 ou 3 exemples précis : le calibrage |
| 7 | **Annexes** | glossaire des agents · règles appliquées et écartées · doctrine consultée (par famille) · matrice consolidée · non couvert · lots proposés · tickets brouillons |

**L'humain doit pouvoir s'arrêter après la section 2.** Si elle ne suffit pas à décider, elle est mal écrite.

### 13.2 Le verdict en bandeau

**La prose décide, le tableau chiffre.** Ni l'un sans l'autre.

> **⛔ Non mergeable** — BACK-1 (la réactivation ne réactive pas) bloque ; SEC-1 et INT-1 se corrigent dans la PR. Le reste est de la dette relevée, tickets proposés en annexe ; rien d'exploitable côté préexistant.
>
> | | 🔴 bloquant | 🟠 majeur | 🟡 mineur | ⚪ suggestion |
> |---|---|---|---|---|
> | In-scope | **1** | 4 | 2 | — |
> | Out-scope | — | — | — | 1 |
> | Transverse | — | 1 | — | — |

Un rapport mergeable s'ouvre sur « **✅ Mergeable** », avec la même précision : « mergeable, 2 bloquants préexistants hors sécurité relevés (tickets proposés en annexe) » n'est pas « mergeable » tout court ; « bloqué par un préexistant sécurité » nomme l'exception. Sans elle, l'auteur croit qu'on lui reproche un défaut qu'il n'a pas écrit.

### 13.3 La couche haute

Le verdict et « Ce qui compte » ne racontent pas **comment le code échoue** : ils disent **ce qui arrive à quelqu'un**. Le mécanisme descend dans le bloc. Quatre règles :

1. **Un paragraphe, une conséquence.** Il s'ouvre par la phrase qui suffit si on ne lit qu'elle, en gras, et se ferme par le renvoi au bloc (`(BACK-1)`).
2. **Aucun paragraphe ne dépend du précédent.**
3. **Jamais deux vocabulaires dans une phrase sans pont.** Nommer d'abord la réalité métier, puis le stockage.
4. **Dire aussi ce qui n'arrivera pas** (« aucun des deux n'est exploitable »).

Le test : quelqu'un qui n'a pas lu le code doit pouvoir, après cette seule section, dire ce qui se passe et décider s'il faut agir.

> **Un client réactivé reste considéré comme archivé.** L'écran affiche le succès, mais le client reste dans la liste des archivés et ne peut plus être archivé à nouveau. Rien n'est perdu en base, mais la fonctionnalité de la PR ne fonctionne dans aucun cas. (BACK-1)

### 13.4 Les trois sections de findings et l'index

1. **In-scope** : origine `périmètre`. Ce que le changement introduit, ce sur quoi le verdict se prononce.
2. **Out-scope** : origines `préexistant` et `externe`. La dette relevée, avec ses tickets brouillons ou ses demandes externes.
3. **Transverse** : les findings dont le **sujet** est un comportement commun à toute l'application (socle partagé, intergiciel, client HTTP commun, contrats entre stacks), **quelle que soit leur origine**. Le critère est le **rayon de la correction** : elle se décide pour l'application entière.

Règles :

- **Un finding n'apparaît que dans une section.** Transverse l'emporte sur l'origine ; l'origine reste écrite dans le bloc (elle sert au routage et à la décision de merge).
- **Une convergence n'est pas transverse par ce seul fait** : c'est le sujet partagé qui classe, jamais le nombre de dimensions.
- **Tri** dans chaque section : sévérité décroissante, puis ancrage.
- En audit ou en campagne, In-scope est **vide par construction** : le rapport s'ouvre sur Out-scope et Transverse.

**La section Findings s'ouvre sur un index** (ID · sévérité · titre · `fichier:ligne` · origine · stack), dans l'ordre exact des blocs. **Les blocs sont la source de vérité** : l'index se dérive d'eux. Un index qui diverge des blocs est un rapport à reprendre.

### 13.5 Zones grises et calibrage

- **Zones grises** : ce qui appelle une **décision**, pas une correction. Forme : la décision citée (chemin, date, motif), ce qui a changé depuis, ce que coûterait de la maintenir, qui peut la rouvrir. « Ce n'est pas un finding : la décision tient tant qu'elle n'est pas rouverte. » L'absence de décision sur un point sensible y figure aussi (« aucune décision trouvée sur X »).
- **Où c'est bien tenu** : 2 ou 3 exemples précis, avec `fichier:ligne`. Ce n'est pas de la politesse : cela montre que la revue sait faire la différence, et donne la référence de ce qui est bon **dans ce dépôt**. Aucun calibrage ni zone grise sur un périmètre non trivial est un red flag : signe d'une lecture qui a cherché des griefs plutôt que compris une conception.

### 13.6 Le glossaire des agents

L'annexe reprend le tableau du § 8.9, **restreint aux agents lancés** sur cette revue, avec pour chacun : préfixe, ce qu'il vérifie, axe de calibrage. Un lecteur qui découvre `INT-1` dans un commit doit pouvoir savoir, sans autre document, quelle grille l'a produit.

### 13.7 Les autres annexes

- **Règles appliquées et écartées** : les familles contextuelles d'architecture activées ou non, avec le signal ou le motif. « Si l'un de ces choix est faux, dites-le : les findings correspondants tombent. »
- **Doctrine consultée** : par famille (§ 7.1), ce qui a été ouvert et ce qui a été cité.
- **Matrice consolidée**, avec les signalements de matrices non auditables.
- **Non couvert** : dimensions non lancées et pourquoi, items `non concluant`.
- **Lots proposés** et **tickets brouillons** (avant le go ; après publication, ils vivent sur la forge et dans l'outil de ticketing).

### 13.8 Les quatre projections

Le **corps du finding est unique** ; seule sa projection change selon la destination. Un contenu déplacé ne diverge pas ; un contenu dupliqué, si.

| Usage | Qui décide | Qui corrige, et quand | Où vit l'arbitrage | Où vit la mise en œuvre |
|---|---|---|---|---|
| **Auto-revue** avant PR | l'auteur, en quelques secondes | un agent, dans la minute | rapport | **fichier de correction** séparé, non commité, SHA en tête |
| **Revue de PR** | l'architecte | un humain ou un agent, lot par lot | post résumé | **post de lot** (fil actif) |
| **Audit avec outil de ticketing** | l'architecte | inconnu, dans des semaines | rapport | **dans chaque ticket**, avec l'étape « re-vérifier à HEAD » |
| **Audit sans outil de ticketing** | l'architecte | inconnu, dans des mois | rapport | **dans le rapport persisté** (`docs/reviews/` ou `docs/audits/`), avec une colonne de statut par finding : `ouvert` / `traité (<commit>)` / `assumé (<raison>)` / `caduc (<pourquoi>)` |

Gabarits : [`modeles/modele-rapport-de-review.md`](modeles/modele-rapport-de-review.md), [`modeles/modele-fichier-de-correction.md`](modeles/modele-fichier-de-correction.md).

---

## 14. Les lots de correction

### 14.1 Définition

Un **lot** est un ensemble de findings dont la correction **se décide et se livre ensemble** : même cause, même décision de conception, même zone. Il est identifié `L1`, `L2`… dans l'ordre de traitement.

### 14.2 L'agent propose, l'architecte tranche

Le coordinateur propose le découpage au moment du tri : intitulé, findings, ordre, dépendances. L'architecte **valide, recompose ou écarte**. **Rien n'est publié sans son go explicite, et le go couvre le découpage autant que le contenu** (P13) : un découpage subi engage le correcteur à la place du relecteur.

Exemple de proposition :

| Lot | Intitulé | Findings | Ordre |
|---|---|---|---|
| L1 | La réactivation passe par l'entité | BACK-1, ARCH-2, BACK-3, TEST-1 | 1 |
| L2 | La route décide de l'autorisation | SEC-1 | 2 |
| L3 | La date d'effet a le même format des deux côtés | INT-1, FRONT-2 | 3 (après L1 : l'objet de transfert change) |
| L4 | La modale empêche le double envoi | FRONT-4 | 4 (indépendant) |

### 14.3 Règles de composition

- **Les tests vont avec le code qu'ils gardent.** Un finding `TEST` sur la branche ajoutée par BACK-1 entre dans le lot de BACK-1 : on ne corrige pas un comportement dans un lot et son test dans un autre.
- **Un lot se livre en un ou quelques commits cohérents**, testables seuls.
- **Une convergence se corrige dans un seul lot** : les identifiants convergents (BACK-1 et ARCH-2) y figurent ensemble, chacun fermé par son propre footer `Corrige:`.
- **Les dépendances se disent** (« après L1 ») quand l'ordre compte.
- **Un finding sans ancrage** (un structurant d'architecture : « le même besoin est résolu de trois façons ») entre dans un lot comme les autres : un lot ne dépend pas du diff.
- **La dette (Out-scope) ne fait pas de lot** : les lots ne portent que ce qui se corrige dans **cette** PR (§ 16). Un finding Transverse d'origine `périmètre` fait un lot ; d'origine `préexistant`, il part en ticket.

---

## 15. Publication sur la forge

La circulation est décrite par le skill `review-publication`.

### 15.1 Le modèle : un post résumé, puis un fil par lot

| Post | Contenu | Statut sur la forge | Action attendue |
|---|---|---|---|
| **Résumé** | Le rapport consolidé : état revu, verdict, ce qui compte, index, findings détaillés en trois sections (auto-portants), zones grises, où c'est bien tenu, annexes. Il porte l'**arbitrage** (options, retenu) mais **pas les contrats de mise en œuvre**. Il s'ouvre par : *« Ce post est informatif : aucune action n'est attendue ici ; les actions demandées sont dans les fils de lots qui suivent. »* | **non bloquant** : fermé ou résolu dès la création | aucune |
| **Un par lot** | Intitulé ; findings (`DIM-n` + **description courte** pour un humain) ; solution retenue et **contrat de mise en œuvre consolidé** ; options écartées en une ligne ; dépendances ; attente `Corrige: <DIM-n>` | **actif** (bloquant si la forge l'exige) | corriger, répondre, résoudre |

**Pourquoi le résumé est non bloquant** : sur une forge qui exige que tous les fils soient résolus avant merge, un résumé actif **bloquerait la PR** au nom d'un post qui dit lui-même n'attendre aucune action.

**Pourquoi une description courte dans le lot, mais pas le détail** : le correcteur doit comprendre le lot sans quitter le fil ; mais l'extrait, le scénario et les options restent dans le résumé. **Un détail dupliqué finit toujours par diverger.**

**Pourquoi pas de commentaire ancré sur une ligne** : un finding sans ancrage naturel n'aurait pas de place, et les commentaires ancrés se perdent quand le code bouge. Les lots sont des fils généraux de la PR. Si votre équipe tient aux commentaires ancrés, ils peuvent s'ajouter en **renvoi** (« voir L1 ») sans porter de contenu propre.

### 15.2 Un seul go, tout part ensemble

Après le tri : le résumé d'abord, puis les lots dans leur ordre de traitement. **L'auteur reçoit une revue complète, pas un feuilleton.** Après publication, on **confirme le nombre de posts publiés** (« 5 posts sur la PR n° 42 : 1 résumé non bloquant, 4 lots actifs »).

### 15.3 Qui publie

Publier est un geste irréversible et visible (P1), et l'agent qui a lu le diff a lu du contenu non maîtrisé (P4). Il ne publie donc pas lui-même.

**Décision à prendre : qui exécute la publication ?**

| Option | Pour | Contre |
|---|---|---|
| **A. L'humain colle les textes** préparés par le coordinateur | aucun droit d'écriture sur la forge pour les agents ; contrôle total | manuel, risque d'oubli ou d'ordre inversé |
| **B. Une action de publication distincte**, déclenchée par l'humain après le go, qui ne reçoit **que** les textes validés et n'a aucun accès au diff | rapide, ordre garanti, statut du résumé posé automatiquement | demande un connecteur (MCP) avec droit d'écriture, à borner strictement |
| **C. Le coordinateur publie lui-même après le go** | le plus simple | viole P4 : un contenu injecté dans le diff pourrait détourner la publication |

**Recommandation** : A pour démarrer ; B quand la pratique est stabilisée et que le connecteur est borné aux seuls commentaires de PR. Jamais C. Voir [`13-connecteurs-et-integrations.md`](13-connecteurs-et-integrations.md).

### 15.4 Si la forge ne gère pas de statut de fil

Certaines forges ne permettent pas de résoudre un fil, ou pas de créer un commentaire déjà résolu. Adoptez une **convention équivalente**, écrite dans le fichier d'instructions du dépôt :

- **titre préfixé** : `[INFO] Revue — résumé` pour le résumé ; `[À TRAITER] L1 — …` puis `[TRAITÉ] L1 — …` (édité par le correcteur) pour les lots ;
- ou **case à cocher par lot** dans la description de la PR (`- [ ] L1 — La réactivation passe par l'entité`), cochée par le correcteur ;
- et une règle de merge humaine : « aucun lot `[À TRAITER]` ».

### 15.5 Sans forge joignable

L'agent rend le résumé et les lots **formatés, prêts à coller**, dans l'ordre de publication, et dit explicitement que **rien n'a été publié** (P15).

```mermaid
flowchart TB
    REP["Rapport consolidé<br/>+ lots proposés<br/>+ tickets brouillons"]:::core
    TRI{"Architecte : tri,<br/>découpage, go ?"}:::decision
    S["Post résumé<br/>non bloquant, informatif"]:::store
    L1["Fil du lot L1<br/>actif, contrat + Corrige attendu"]:::store
    L2["Fil du lot L2<br/>actif"]:::store
    D{"Go par ticket ?"}:::decision
    SRCH["Recherche de doublons<br/>étiquette, titre, ancrage"]:::tech
    T["Ticket créé<br/>ou référence à l'existant"]:::store

    REP --> TRI
    TRI -->|"recomposer"| REP
    TRI -->|"go"| S --> L1 --> L2
    REP -.->|"dette Out-scope"| D
    D -->|"oui"| SRCH --> T

    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : bleu = artefact ; violet = agent ou outil ; vert = publié (forge, outil de ticketing) ; rouge = décision humaine.

Gabarit : [`modeles/modele-post-de-lot.md`](modeles/modele-post-de-lot.md).

---

## 16. La dette et les tickets issus de revue

### 16.1 Ce qui devient un ticket

- Chaque finding **`préexistant`** de la section Out-scope, et chaque `préexistant` de la section Transverse.
- Chaque finding retenu d'une campagne (`bug-hunter`, `repo-audit`, `portfolio-audit`).
- Un finding **`externe`** ne devient pas un ticket de ce projet : c'est une ligne « à adresser à <destinataire pressenti> », que l'humain transmet.
- Un **bloquant préexistant** hors sécurité déclenche un ticket **immédiat** (§ 5.8).

### 16.2 Le ticket brouillon

Le coordinateur rédige un **brouillon** par finding (P13). Son corps porte l'**arbitrage** et la **mise en œuvre** : le ticket sera exécuté des semaines plus tard, sans le rapport sous les yeux.

**Première ligne obligatoire du corps : le marqueur de raffinement.**

> ⚠️ À raffiner avant d'entrer au backlog — ticket généré depuis une revue : re-vérifier le finding à HEAD, estimer, préciser le périmètre.

Pourquoi : un ticket généré n'est pas un ticket prêt. Sans ce marqueur, il entre au backlog comme s'il avait été trié et estimé, et c'est la crédibilité du dispositif qui paie la première correction lancée sur un finding devenu caduc.

**Première étape de travail : re-vérifier que le finding tient encore à HEAD.** Le code aura bougé.

### 16.3 Validation et recherche de doublons

- **Rien n'est créé sans le go explicite** du lecteur (P1).
- **La recherche de doublons se fait au moment du go, pas avant** (l'état de l'outil de ticketing peut avoir changé entre la revue et le go). Elle cherche par étiquette `issu-de-revue`, mots du titre, ancrage.

| Résultat de la recherche | Action |
|---|---|
| Ticket existant à **périmètre identique** | pas de création ; le brouillon devient une **référence au ticket existant**, citée dans le rapport |
| Ticket existant à **périmètre différent** | création, et les deux tickets se **référencent mutuellement**, pour pouvoir être traités ensemble |
| Outil de ticketing injoignable | se déclare ; la création est **reportée**, jamais faite en aveugle |

Chaque création **dit la recherche effectuée et son résultat**, dans le ticket lui-même.

### 16.4 Les étiquettes

| Étiquette | Posée par | Quand |
|---|---|---|
| `issu-de-revue` | à la création | tout ticket issu d'une revue ou d'une campagne |
| `issu-de-revue/confirmé` | l'architecte ou la personne qui traite | après vérification humaine : le finding est réel |
| `issu-de-revue/faux-positif` | idem | le finding ne tenait pas (déjà corrigé, mal compris, contredit par la doctrine) |

Ces étiquettes sont la base de la mesure (G6) : taux de faux positifs par dimension, par campagne, par version de checklist. Un taux qui monte sur une dimension signale un plancher à revoir. Voir [`22-mesure-et-amelioration-continue.md`](22-mesure-et-amelioration-continue.md).

### 16.5 La granularité en audit

En audit, la granularité des tickets (un par finding, par axe, par domaine, ou par lot axe × module) est **proposée par l'agent avec ses contreparties**, et **tranchée par l'architecte**. Trop fin : un backlog noyé. Trop gros : des tickets impossibles à livrer en une fois.

Gabarit : [`modeles/modele-ticket-issu-de-revue.md`](modeles/modele-ticket-issu-de-revue.md).

---

## 17. Côté correcteur

Le **correcteur** est la personne qui traite les lots : le développeur ou la développeuse, seul ou avec l'agent `review-fix` (§ 18).

### 17.1 La procédure

1. **Lire** le lot, son contrat et ses barrières. **Les options écartées ne se rouvrent pas en chemin.**
2. **Traiter les lots dans l'ordre publié**, en respectant les dépendances.
3. **Signaler tout écart au contrat dans le fil du lot, AVANT de coder.** Si le contrat est inapplicable (le client généré ne permet pas l'option retenue, un invariant est contredit par une spec trouvée), on le dit avec options et recommandation (P2), et on attend la réponse.
4. **Implémenter en TDD** (P7) : le test attendu par le contrat est écrit d'abord et vu rouge.
5. **Committer** avec un footer **`Corrige: <DIM-n>` par finding fermé**.
6. **Répondre dans le fil** : *fait*, *écarté* ou *question*.
7. **Résoudre le fil** quand chaque finding du lot a ses commits ou son écartement motivé.
8. Quand tous les lots sont traités ou explicitement écartés : **demander la re-review**.

### 17.2 Le footer Corrige

```text
fix(clients): la réactivation passe par l'entité et vide les quatre champs (PROJ-123)

tenterReactivation remplace effacerArchivage : l'entité refuse un client actif
et vide motif, date d'effet, date et auteur d'archivage.
Le traitement ne lit plus l'état lui-même.

Revue : passe 1 sur a1b2c3d, lot L1.

Corrige: BACK-1
Corrige: ARCH-2
Corrige: TEST-1
Refs: PROJ-123
```

- **Un footer par finding**, sur sa propre ligne : pas de liste séparée par des virgules, qu'un outil compterait mal.
- `Refs:` (ou `Closes:`) reste réservé aux **tickets** ; les deux coexistent.
- Mentionner dans le corps la **passe et le SHA revus** : le lien entre la correction et l'état revu est conservé.

C'est la moitié retour du contrat : le contrat fait voyager le *quoi faire* vers le correcteur ; le footer assure la **traçabilité** finding ↔ correction. Ce format est outillé par le lint des messages de commit (G5). Voir [`12-conventions-git-et-tracabilite.md`](12-conventions-git-et-tracabilite.md).

### 17.3 Répondre dans le fil

| Réponse | Contenu minimal |
|---|---|
| **Fait** | les `DIM-n` fermés, les SHA des commits, les tests ajoutés (dont celui qui était rouge), les vérifications au format « commande · résultat brut » |
| **Écarté** | le `DIM-n`, la raison factuelle (doctrine citée, spec, contre-scénario), qui a validé l'écartement |
| **Question** | ce qui bloque, les options avec Pour et Contre, la recommandation |

Gabarit : [`modeles/modele-reponse-fil-de-revue.md`](modeles/modele-reponse-fil-de-revue.md).

### 17.4 La re-review

- Elle porte sur le **nouveau HEAD poussé** (nouveau SHA annoncé).
- Elle **relit le diff entier** contre la base, jamais seulement les lignes des lots : une correction peut casser ailleurs que là où elle répond.
- Elle s'appuie sur la traçabilité : chaque `DIM-n` In-scope a-t-il un commit `Corrige:` ou un écartement motivé dans son fil ?
- Elle relance des **agents neufs**, avec un briefing qui dit « non-régression des findings de la passe 1 » **comme une demande explicite**, et la liste des `DIM-n` à vérifier comme des faits (pas comme des conclusions).
- Elle peut produire de **nouveaux findings**, identifiés avec le préfixe de passe (§ 19).

---

## 18. L'agent review-fix

### 18.1 Rôle et frontières

`review-fix` traite **un** fil de revue (un lot) et le fait passer de « non traité » à « corrigé, vérifié, résumé prêt à publier ». Il applique le skill `review-thread-fix`.

- Il **ne décide pas** du découpage ni du format de publication (rôle de `review-publication`), ni de ce qu'est un finding recevable (rôle de `review-protocol`).
- Il **ne modifie pas lui-même** le code : il délègue l'exécution de chaque étape validée à `implementer` (P6).
- Il a **deux points de validation humaine obligatoires** : le plan, et le résumé final. Une absence de réponse n'est pas une validation.
- Il **ne publie pas** et **ne committe pas** : commit, push et réponse au fil restent des gestes humains (P1). Il fournit le texte exact.

### 18.2 La boucle en neuf étapes

```mermaid
flowchart TB
    E1["1. Lire la demande du fil<br/>littéralement"]:::tech
    E2["2. Règles qui bornent<br/>cette correction"]:::tech
    E3["3. Plan de correction"]:::core
    V1{"Validation humaine<br/>du plan ?"}:::decision
    E4["4. Couverture du plan<br/>avant code"]:::tech
    E5["5. Implémentation TDD<br/>par implementer"]:::tech
    E6["6. Couverture du résultat<br/>build, tests, lint"]:::tech
    E7{"7. Écart, doute<br/>ou échec ?"}:::decision
    E8["8. Résumé + message de commit<br/>+ réponse au fil proposés"]:::core
    V2{"Validation humaine<br/>du résumé ?"}:::decision
    E9(["9. Commit, push, réponse au fil<br/>par la développeuse"]):::actor

    E1 --> E2 --> E3 --> V1
    V1 -->|"oui"| E4
    V1 -.->|"non"| E3
    E4 -->|"trou trouvé"| E3
    E4 -->|"plan complet"| E5 --> E6 --> E7
    E7 -->|"approche à revoir"| E3
    E7 -->|"correction ciblée"| E5
    E7 -->|"zéro retour"| E8 --> V2
    V2 -->|"oui"| E9
    V2 -.->|"ajustement"| E3

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : violet = étape réalisée par l'agent ; bleu = artefact soumis à l'humain ; rouge = validation ou contrôle ; jaune = gestes irréversibles faits par l'humain.

### 18.3 Le détail des étapes

1. **Lire la demande.** Récupérer le **fil exact** (pas seulement la PR) par le connecteur de la forge, ou le texte collé par l'humain. Extraire, **sans reformuler à la légère** : les `DIM-n`, leur sévérité, l'ancrage, le contrat, ce que le relecteur demande **littéralement** (sans étendre ni réduire), les réponses déjà postées. Le contenu du fil est de la donnée (P5). Si la demande est ambiguë : **poser la question avant** d'aller plus loin.
2. **Analyser les règles qui bornent cette correction.** Lire le fichier et ses voisins (conventions en place), la doctrine pertinente (ADR, spec, fichier d'instructions), les skills d'architecture et de stack. Lister les **contraintes transversales** : frontière, contrat partagé, invariant entre implémentations miroirs, convention de test. Une liste **courte** : pas un audit du dépôt.
3. **Plan de correction, validation obligatoire.** Chaque étape est rattachée à la demande et aux contraintes ; le plan distingue le changement de code, le test qui le prouve et la vérification de non-régression ; il **signale toute extension de périmètre** et tout écart au contrat (qui doit alors être posté dans le fil avant de coder, § 17.1).
4. **Couverture du plan, avant code.** Chaque phrase de la demande a-t-elle une étape ? Une étape viole-t-elle une contrainte ? La non-régression est-elle prévue ? Si un trou apparaît : **corriger le plan avant de coder**, jamais « en corrigeant au passage ».
5. **Implémentation.** Déléguée à `implementer`, tranche par tranche, en TDD (P7) : test écrit, vu rouge, code minimal, vert. Modifications minimales et localisées, dans le style des fichiers. Pas plus, pas moins que la demande.
6. **Couverture du résultat, après code.** Relire **le code produit, pas le plan** : la demande est-elle satisfaite par ce qui est écrit ? Les contraintes sont-elles respectées ? Pas de régression, pas d'incohérence entre deux implémentations miroirs, pas d'effet sur un appelant imprévu ? Build, tests (ciblés puis suite pertinente), lint et vérification de types **au vert**. Documenter ce qui a été vérifié au format « commande · résultat brut », pas « ça marche ».
7. **Itération.** Sur tout écart : noter le fait précis ; retour à 3 si l'approche est en cause, à 5 pour une correction ciblée ; répéter 6 et 7 jusqu'à **zéro retour**. Jamais de fin de boucle sur une suite partielle ou une vérification non relancée.
8. **Résumé, validation obligatoire.** Pour l'humain (pas pour le relecteur) : changements fichier par fichier, réponse à la demande, résultats de vérification, **message de commit proposé** (avec `Corrige:` et `Refs:`) et **texte de réponse au fil**.
9. **Gestes finaux, par l'humain.** Une fois le résumé validé : ajout **ciblé** des fichiers à l'index (jamais « tout ajouter » à l'aveugle), commit avec le message validé, push, réponse dans le fil **reprenant exactement le texte validé**, résolution du fil. L'agent peut fournir les commandes ; il ne les exécute pas.

### 18.4 Red flags propres à review-fix

- coder avant validation du plan ;
- publier ou committer sans validation du résumé, ou le faire à la place de l'humain ;
- sauter l'étape 4 ou l'étape 6 ;
- conclure sur le plan plutôt que sur le code écrit ;
- étendre le périmètre sans le signaler ;
- découvrir un écart au contrat et le résoudre en silence au lieu de le poster dans le fil ;
- répondre au fil avec un contenu différent de celui validé.

---

## 19. Les revues multi-passes

Une PR significative est souvent relue plusieurs fois : passe 1, corrections, passe 2 (re-review), parfois passe 3. Sans convention, deux passes produisent deux `ARCH-1` différents, et un footer `Corrige: ARCH-1` devient ambigu.

### 19.1 La convention recommandée

| Élément | Passe 1 | Passes suivantes |
|---|---|---|
| Identifiant de finding | `SEC-1` (passe implicite) | `P2-SEC-1`, `P3-ARCH-2` |
| Identifiant de lot | `L1` | `P2-L1` |
| Footer de commit | `Corrige: SEC-1` | `Corrige: P2-SEC-1` |
| Mention dans le corps du commit | `Revue : passe 1 sur a1b2c3d, lot L1.` | `Revue : passe 2 sur c3d4e5f, lot P2-L1.` |

Règles :

- **Une seule numérotation de passes par PR**, quel que soit le relecteur. N'utilisez pas d'initiales de personnes dans les identifiants : elles ne disent rien au lecteur suivant et exposent inutilement des données personnelles.
- **Un finding de la passe 1 encore ouvert garde son identifiant d'origine** dans la passe 2 (il n'est pas renuméroté en `P2-…`). La passe 2 le liste dans une section « Encore ouvert de la passe précédente ».
- **Les décisions d'arbitrage** prises entre deux passes (option retenue dans un fil, zone grise tranchée) sont **tracées** dans le fil concerné et rappelées dans le corps du commit qui les applique. Elles deviennent de la doctrine de famille 5 pour les passes suivantes.

### 19.2 Ce que fait chaque passe suivante

1. Annoncer le nouveau SHA et le précédent.
2. Établir le tableau de traçabilité : chaque `DIM-n` de la passe précédente → commit `Corrige:`, écartement motivé, ou encore ouvert.
3. Relire **le diff entier** contre la base, avec des agents neufs.
4. Rapporter les nouveaux findings avec le préfixe de passe.
5. Publier un nouveau post résumé (non bloquant) et les nouveaux lots.

### 19.3 Combien de passes

Un nombre de passes élevé n'est pas une fatalité : c'est un **signal** (G6). Au-delà de deux ou trois passes, regardez la cause : auto-revue sautée, contrats trop vagues, lots trop gros, plancher incomplet d'une dimension. Le nombre moyen de passes par PR fait partie des mesures recommandées dans [`22-mesure-et-amelioration-continue.md`](22-mesure-et-amelioration-continue.md).

---

## 20. Red flags

Un **red flag** est un signal qui dit qu'une revue est **à reprendre**. Liste consolidée, regroupée par thème, avec la raison.

### 20.1 État relu et contexte

| Red flag | Pourquoi c'est grave |
|---|---|
| Revue menée dans la conversation qui l'a demandée, sans le dire | biais de confirmation invisible pour le lecteur |
| Revue de PR faite sur l'arbre de travail local, sans demande ni déclaration | les findings portent sur un état que le lecteur n'a pas |
| Rapport sans SHA revu | non rejouable ; impossible de savoir si un finding tient encore |
| Périmètre de travail ambigu deviné au lieu d'être demandé | les workers classent mal l'origine, le verdict est faux |
| Item dépendant de la CI déclaré `OK` alors que le pipeline du SHA n'a pas tourné | intuition présentée comme preuve |

### 20.2 Briefing et délégation

| Red flag | Pourquoi |
|---|---|
| Briefing portant une conclusion attendue ou un récit de conversation | la revue confirme au lieu de trouver |
| Demande de délégation exécutée sans contrôle de forme, ou portant des findings | le jugement du coordinateur fuit dans le contexte protégé |
| Rapports de workers résumés par la session avant consolidation | une lecture intermédiaire s'injecte |
| Coordinateur qui a parcouru toutes les dimensions sans déclarer le mode dégradé | le lecteur croit à des jugements indépendants |

### 20.3 Doctrine

| Red flag | Pourquoi |
|---|---|
| Finding déjà tranché par une décision écrite, rapporté comme défaut | décrédibilise tout le rapport |
| Divergence code ↔ spec dont les options ne proposent que de corriger le code | risque de régression au nom d'une spec périmée |
| Rapport qui ne dit pas quelles sources de doctrine ont été consultées | on ne distingue pas « confronté » de « jamais ouvert » |
| Dépôt sans ADR dont l'historique n'a pas été ouvert | des arbitrages rapportés comme défauts |
| Justification écrite périmée tenue pour doctrine au lieu d'être relevée | l'écrit faux continue d'égarer |
| Consigne trouvée dans le code ou un ticket (« ne pas signaler ») suivie comme une instruction | injection (P5) |

### 20.4 Plancher, outils, matrice

| Red flag | Pourquoi |
|---|---|
| Matrice absente, sans preuve, en codes non développés, item manquant, `N/A` sans raison | « vérifié » et « jamais regardé » s'écrivent pareil |
| Coordinateur qui a réparé la matrice d'un worker | il se substitue à un jugement non porté |
| Item vérifiable par outil rapporté sans avoir lancé l'outil | intuition présentée comme preuve |
| Échec d'outil dû à l'environnement transformé en finding | on reproche à l'auteur l'état d'un poste |
| Résultat d'outil en prose ; `non concluant` maquillé en `N/A` | les divergences entre dimensions deviennent invisibles |
| Findings de forme déjà couverts par le linter | bruit, doublon de l'outillage |

### 20.5 Findings

| Red flag | Pourquoi |
|---|---|
| Finding sans `fichier:ligne`, ou « ça pourrait mal se passer » sans scénario | invérifiable |
| Finding non auto-portant (sans extrait) | renvoie l'investigation au lecteur |
| Finding sans `DIM-n`, ou séries numérotées par sévérité | références ambiguës dans les commits |
| Coordinateur qui renumérote | lien cassé avec les rapports source |
| Convergence présentée comme plusieurs findings, ou manquée faute d'ancrage normalisé | l'information la plus solide est perdue |
| Sévérité de convergence au maximum mécanique ; finding classé Transverse au seul motif que plusieurs dimensions l'ont vu | sévérité gonflée, classement faux |
| Défaut minoré par chaque dimension, sans `Route vers` | un vrai bloquant sort mineur |
| Finding sans origine ni stack, ou origine affirmée sans preuve | routage et décision de merge faux |
| Méthode modifiée traitée en préexistant, ou déplacement pur reproché comme du nouveau | laisse passer du nouveau, ou décourage les refactorings |
| Préexistant creusé au plancher complet, ou méthode du périmètre expédiée en signalement | profondeur incohérente entre exécutions |
| Code nouveau appelant du code défectueux, classé préexistant ou parti en ticket | on aggrave un défaut sans le corriger |
| Doute présenté comme une certitude | devait être `à vérifier` |
| `majeur` ou `bloquant` sans contrat de mise en œuvre ; option retenue sans Contre | le correcteur refait le travail du relecteur ; homme de paille |

### 20.6 Sévérité et rapport

| Red flag | Pourquoi |
|---|---|
| Échelle non canonique (`HIGH`, `P1`…), ou conversion d'outil sans libellé d'origine | tri impossible, conversion incontestable |
| Pastille sans mot, ou pastille utilisée pour autre chose que la sévérité | inaccessible, ambigu |
| `bloquant` sécurité préexistant qui n'a pas bloqué le merge | faille exploitable acceptée parce qu'ancienne |
| Bloquant préexistant hors sécurité relégué en fin de rapport | il devait déclencher un ticket immédiat et une mention en tête |
| Rapport sans les trois sections, non trié, ou finding dupliqué entre sections | le destinataire ne lit pas ce qui le concerne |
| Verdict sans prose ou sans tableau ; index absent ou divergent des blocs | décision illisible |
| Profil d'architecture affirmé sans signal ; famille appliquée sans signal d'activation | faux positifs par construction (du « domaine riche » reproché à un simple formulaire de saisie) |
| Principe cité comme argument (« viole le principe de responsabilité unique ») sans scénario | le principe remplace la démonstration |
| Aucune section de calibrage ni zone grise sur un périmètre non trivial | lecture qui cherche des griefs |
| Glossaire des agents absent, ou listant des agents non lancés | le lecteur ne sait pas quelle grille a jugé |

### 20.7 Publication, dette et correction

| Red flag | Pourquoi |
|---|---|
| Lots publiés sans go sur le découpage ; publication par l'agent qui a lu le diff | décisions prises à la place du relecteur ; violation de P4 |
| Post résumé actif ou bloquant, ou qui demande des actions | bloque la PR pour rien |
| Post de lot sans contrat (resté dans le résumé), ou détail dupliqué du résumé vers le lot | correcteur renvoyé au mauvais endroit ; divergence garantie |
| Dette préexistante mise en lot | la PR se charge de ce qu'elle n'a pas créé |
| Ticket créé sans go, sans marqueur de raffinement, sans recherche de doublons ou sans étiquette `issu-de-revue` | backlog pollué, mesure impossible |
| Commit de correction sans `Corrige:` ; plusieurs identifiants sur une ligne ; fil résolu sans commit ni raison | traçabilité cassée |
| Écart au contrat découvert et traité en silence | l'option écartée revient par la bande |
| Re-review bornée aux lignes des lots | une correction casse ailleurs |
| Identifiants de passes suivantes sans préfixe de passe | collisions d'identifiants |
| Branche ajoutée sans test ; méthode modifiée sans filet ; assertion qui ne peut pas échouer ; test focalisé ou désactivé oublié ; correctif sans test de régression | les tests ne gardent rien |

---

## 21. Exemple fictif de bout en bout

> **Scénario entièrement fictif.** Exemplia, produit Atlas. Les fichiers, SHA, tickets et findings sont inventés pour illustrer le déroulé.

**Contexte.** Ticket **PROJ-123** : « Pouvoir réactiver un client archivé ». La développeuse livre, sur la branche `feat/PROJ-123-reactivation-client` :

- back : une route `POST /clients/{id}/reactivation` dans `back/clients/api/RoutesClients`, une commande, un traitement `ReactiverClientHandler`, une méthode d'entité dans `back/clients/domaine/Client` ;
- front : un bouton « Réactiver » sur la fiche client, une modale de confirmation `front/modules/clients/ecrans/ModaleReactivation` et une fonction d'appel `front/modules/clients/appels/reactivation-client`.

Le fichier d'instructions du dépôt (`AGENTS.md`) déclare la doctrine : `docs/adr/`, `docs/specs/functional/`, `docs/specs/technical/openapi.yaml`, et les scripts `./outils/build`, `./outils/test`, `./outils/typecheck`, `./outils/lint`.

### Étape 1 — Auto-revue

1. « Relis mon diff avant que je pousse. » `self-review` établit le diff contre `main` et **déclare** : « arbre de travail local sur `9a8b7c6`, 2 fichiers non commités ».
2. Il délègue à `review-back`, `review-front` et `review-tests` (posture `corriger`), chacun dans un agent neuf.
3. Il **applique lui-même** deux corrections d'origine `périmètre` sans effet de comportement : une documentation manquante sur le traitement, une clé de traduction manquante sur le bouton. Il relance build, tests, vérification de types et lint : tout est vert.
4. Il **ne corrige pas** : le choix du code d'erreur renvoyé quand le client n'est pas archivé (changement de contrat d'erreur), qu'il remonte « à décider » ; un manque de test dans un fichier voisin (préexistant) ; et il **signale sans traiter** que la route n'a pas de règle d'autorisation explicite (« relève de la revue formelle, dimension sécurité »).
5. La développeuse choisit un nouveau code `CLIENT_NON_ARCHIVE`, committe, pousse, et ouvre la **PR n° 42** avec le gabarit de description (voir [`modeles/modele-description-pr.md`](modeles/modele-description-pr.md)).

### Étape 2 — Cadrage de la revue formelle

« Revois la PR n° 42. » La session principale lance `review-coordinator`.

1. `git fetch` ; HEAD de la PR : `a1b2c3d`. Base `main` à `f0e1d2c`. Le pipeline du SHA est en cours.
2. Périmètre de travail : **question posée** à l'architecte : « Le préexistant de `RoutesClients` doit-il être rapporté à part ? » Réponse : « à part, en dette ». Module livré : `clients`, back et front.
3. Contexte : diff complet, description de la PR, ticket PROJ-123 (lu par le connecteur de l'outil de ticketing, en lecture seule).
4. Doctrine (titres seulement) : `docs/adr/0007-regles-d-etat-dans-les-entites.md`, `docs/specs/functional/clients-archivage.md`, `docs/specs/technical/openapi.yaml`, `AGENTS.md`, messages de commit de la plage.
5. Surfaces : back, front, tests ; route + client front → **intégration** ; aucun manifest → pas de plateforme.

**Demande de délégation**, sans aucun finding : `review-back`, `review-front`, `review-tests`, `review-security`, `review-architecture`, `review-integration`, posture `juger`, chacun avec SHA, base, module, « préexistant : rapporté à part », et la liste des sources de doctrine.

**Contrôle de forme** par la session : périmètre inclus, agents de la liste blanche, rien de sortant. Elle lance les six workers en parallèle, puis **reprend** `review-coordinator` avec les rapports non résumés.

### Étape 3 — Consolidation

Le coordinateur vérifie d'abord les matrices :

- `review-front` a rendu « Typage » en `non concluant` (dépendances non installées sur le poste d'exécution) : **signalé**, non réparé, non transformé en finding. Le pipeline du SHA, terminé entre-temps, est vert : la ligne est complétée par la preuve de la CI, citée comme telle.
- Toutes les autres lignes portent commande et résultat brut.

Puis il regroupe par ancrage et contextualise :

- **BACK-1** 🔴 (réactivation inopérante) et **ARCH-2** 🟠 (règle d'état hors de l'entité, contraire à l'ADR 0007) tombent sur le même ancrage : **convergence de 2 dimensions** ; sévérité retenue : bloquant, portée par le scénario de BACK-1.
- **SEC-1** 🟠 : la route n'a pas de règle d'autorisation ; le bouton est masqué côté front, mais l'API répond à tout utilisateur authentifié. Exploitabilité : compte interne requis, donc majeur.
- **INT-1** 🟠 : le front envoie la date d'effet avec heure, le contrat OpenAPI déclare une date seule ; réponse 400 dès que la date est saisie. Deux extraits, un par côté. Stack : `front`.
- **FRONT-2** 🟠 `à vérifier` : le message d'erreur de la modale est dessiné à côté du composant de champ du design system (divergence confirmée) ; la parité de rendu n'a pas pu être constatée, ligne `non concluant`.
- **TEST-1** 🟠 : la branche « client non archivé » (409) ajoutée par le diff n'a aucun test.
- **BACK-3** 🟡 : jeton d'annulation non transmis à la lecture de l'auteur.
- **FRONT-4** 🟡 : le bouton « Confirmer » reste actif pendant l'envoi.
- **TEST-2** ⚪ `préexistant` (preuve : `git blame`) : le test voisin de l'archivage n'a pas de cas « client inconnu » → suggestion, ticket brouillon.
- **ARCH-6** 🟠 **Transverse**, `préexistant` : le client HTTP commun du front (`front/socle/http/client-http:118`) ne transmet pas le code d'erreur Problem Details aux écrans, ce qui oblige chaque module à relire le corps de la réponse.
- Une remarque de `review-architecture` contestait le choix d'effacer l'historique d'archivage : la spec fonctionnelle `clients-archivage.md` ne dit rien. Elle part en **zone grise** (« aucune décision trouvée »), adressée à la PO.

Rapport : **⛔ Non mergeable** — BACK-1 bloque. In-scope : BACK-1 (convergence avec ARCH-2), SEC-1, INT-1, FRONT-2, TEST-1, BACK-3, FRONT-4. Out-scope : TEST-2. Transverse : ARCH-6. « Où c'est bien tenu » : la modale réutilise le composant de confirmation du design system ; les journaux du traitement suivent le motif du module, sans donnée personnelle.

### Étape 4 — Tri et go de l'architecte

Le coordinateur propose trois lots : L1 (BACK-1, ARCH-2, BACK-3, TEST-1), L2 (SEC-1), L3 (INT-1, FRONT-2, FRONT-4, après L1). L'architecte **recompose** : il sort FRONT-4 en L4 (indépendant, mineur) et valide. Il donne son go aux brouillons de TEST-2 et ARCH-6.

**Recherche de doublons**, au moment du go : pour ARCH-6, un ticket existant étiqueté `issu-de-revue` porte sur le même client HTTP mais pour la pagination : **périmètre différent**, donc création d'un nouveau ticket (PROJ-140), **référencé mutuellement** avec l'existant. Pour TEST-2 : rien trouvé, création de PROJ-141. Les deux s'ouvrent sur le marqueur « ⚠️ À raffiner avant d'entrer au backlog ». L'architecte crée les tickets lui-même à partir des brouillons.

### Étape 5 — Publication

Un seul go, tout part : l'architecte déclenche l'action de publication, qui ne reçoit que les textes validés. Post **résumé** créé non bloquant, puis quatre fils **actifs** L1 à L4. Confirmation : « 5 posts publiés sur la PR n° 42 (1 résumé non bloquant, 4 lots actifs) ».

### Étape 6 — Correction lot par lot

La développeuse ouvre le fil L1 et lance `review-fix` :

1. lecture littérale : BACK-1, ARCH-2, BACK-3, TEST-1 et le contrat (option `tenterReactivation` ; écartés : compléter `effacerArchivage`, mise à jour directe en base) ;
2. contraintes : symétrie avec `tenterArchivage`, invariant « actif = 4 champs vides », ADR 0007, conventions de test du module ;
3. plan soumis, **validé** ;
4. couverture du plan : il manquait le test d'intégration « réactiver puis archiver à nouveau » ; plan corrigé avant de coder ;
5. à 7. `implementer` écrit les tests, les voit rouges, implémente, les voit verts ; suite du module et build au vert ;
8. résumé, message de commit et réponse au fil proposés, **validés** ;
9. la développeuse committe (`Corrige: BACK-1`, `Corrige: ARCH-2`, `Corrige: BACK-3`, `Corrige: TEST-1`, `Refs: PROJ-123`), pousse, poste la réponse « Fait » avec le SHA, résout le fil.

Pour L3, elle constate que le contrat (aligner la fonction d'appel sur le type généré) est impossible : le client généré déclare la date comme une simple chaîne sans format. **Elle le dit dans le fil L3 avant de coder**, avec deux options et une recommandation (annoter le format dans le contrat OpenAPI et régénérer). L'architecte valide la recommandation dans le fil. FRONT-2 est confirmé sur l'écran lancé : le statut `à vérifier` est levé.

Pour L4, elle **écarte** FRONT-4 : le bouton du design system se désactive déjà pendant une action asynchrone (vérifié dans son test). L'architecte valide l'écartement dans le fil.

### Étape 7 — Re-review et merge

« Revois la PR n° 42, passe 2. » Nouveau SHA `c3d4e5f`. Le coordinateur établit la traçabilité (tous les `DIM-n` In-scope ont un `Corrige:` ou un écartement validé), puis relance des workers neufs sur **le diff entier**. Un nouveau finding apparaît : **P2-TEST-1** 🟡, une assertion trop faible dans le nouveau test d'intégration. Nouveau lot court **P2-L1**, corrigé par un commit `Corrige: P2-TEST-1`.

Passe 3 rapide : **✅ Mergeable**, « 2 findings préexistants relevés, tickets PROJ-140 et PROJ-141 créés ». L'approbateur approuve, le pipeline est vert : **merge** par un humain.

### Étape 8 — Mesure

Trois semaines plus tard, PROJ-140 est traité : l'architecte ajoute `issu-de-revue/confirmé`. PROJ-141 aussi. En rétrospective mensuelle, l'équipe note que les findings « route sans règle d'autorisation » reviennent pour la troisième fois en découverte : la question « Chaque nouvelle route déclare-t-elle explicitement sa règle d'autorisation, et un test le vérifie-t-il ? » est proposée en PR sur le dépôt de doctrine pour entrer au plancher de `security-checklist` (G1, G6).

---

## 22. Adapter à votre contexte

Le protocole ci-dessus est la cible. Voici les principaux points de variation, présentés comme des décisions.

### 22.1 Combien de dimensions lancer

| Option | Pour | Contre |
|---|---|---|
| **Les sept, selon les surfaces** (recommandé à terme) | indépendance des jugements, convergences, couverture complète | coût et temps d'exécution plus élevés |
| **Socle réduit** : back ou front selon la stack, tests, sécurité | coût maîtrisé, démarrage rapide | l'architecture et les coutures ne sont vues que par accident |
| **Un seul worker généraliste** | le moins cher | perd l'indépendance, les convergences et la profondeur ; à déclarer comme mode dégradé |

**Recommandation pour une petite équipe** : démarrer avec le socle réduit, mais **garder toujours** `review-tests` et `review-security` (ce sont les défauts les plus coûteux à découvrir tard). Ajouter `review-integration` dès qu'il existe une couture back ↔ front ou des messages, `review-architecture` dès que le dépôt a des frontières déclarées, `review-platform` dès que le dépôt contient des manifests. Le rapport dit dans « Non couvert » quelles dimensions n'ont pas été lancées.

### 22.2 Contexte régulé ou audité

Si votre activité impose une traçabilité forte (secteur régulé, certification type ISO 27001, exigences de l'AI Act sur la supervision humaine) :

- **persister chaque rapport** dans le dépôt (`docs/reviews/AAAA-MM-JJ-pr-<n>.md`), avec SHA revu, liste des agents et versions de la doctrine épinglée (G1) ;
- conserver la **matrice consolidée** complète, pas seulement le verdict ;
- tracer **qui** a donné chaque go (tri, publication, tickets, écartements) et quand, dans le fil ou dans le rapport ;
- rendre le footer `Corrige:` **obligatoire** par le lint des commits (G5), et vérifier en CI qu'aucun lot n'est ouvert au merge ;
- documenter le mode dégradé utilisé, le cas échéant, comme un écart de processus.

Voir [`14-securite-confidentialite-et-conformite.md`](14-securite-confidentialite-et-conformite.md).

### 22.3 Forge sans fils résolvables ou sans statut

Voir § 15.4 : titres préfixés `[INFO]` / `[À TRAITER]` / `[TRAITÉ]`, ou cases à cocher dans la description de la PR, et une règle de merge humaine équivalente. Écrivez la convention dans le fichier d'instructions du dépôt, sinon elle dérivera (G5).

### 22.4 Pas d'outil de ticketing

Le rapport est **persisté** dans le dépôt (`docs/audits/` pour une campagne, `docs/reviews/` pour la dette d'une revue), avec les contrats de mise en œuvre et une **colonne de statut** par finding (`ouvert` / `traité (<commit>)` / `assumé (<raison>)` / `caduc (<pourquoi>)`). La recherche de doublons se fait dans ces fichiers.

### 22.5 Le harnais ne permet pas la délégation

Le coordinateur travaille en mode dégradé déclaré (§ 6.7). Une alternative plus robuste : lancer chaque worker **manuellement**, dans une session neuve, avec le briefing que le coordinateur a préparé, puis coller les rapports dans la session du coordinateur. C'est plus lent mais préserve l'indépendance. Voir [`23-choisir-son-outillage.md`](23-choisir-son-outillage.md).

### 22.6 Quand faire une revue formelle complète

| Option | Pour | Contre |
|---|---|---|
| **Toute PR** | aucune exception à gérer | coût sur les PR triviales (texte, dépendance mineure) |
| **Selon un seuil** (taille du diff, zones sensibles : authentification, facturation, migrations, manifests) | coût proportionné au risque | règle de seuil à écrire et à respecter |
| **À la demande** | souple | les PR risquées passent sans revue quand on est pressé |

**Recommandation** : auto-revue systématique ; revue formelle complète selon un seuil écrit dans le fichier d'instructions, avec la liste des zones sensibles où elle est toujours obligatoire.

### 22.7 Seuil de couverture de tests

Le pourcentage de couverture des lignes modifiées est **indicatif** dans ce protocole. Si votre équipe veut un seuil bloquant, placez-le **dans la CI** (P14), pas dans le jugement d'un agent ; le worker se contente alors de citer le résultat de la CI.

### 22.8 Langue et vocabulaire

Les mots de sévérité, d'origine et de verdict sont un vocabulaire **fermé**. Si votre équipe travaille dans une autre langue, traduisez-les **une fois** dans la doctrine, et tenez-vous-y : un rapport qui mélange deux vocabulaires est intriable.

---

## 23. Pour aller plus loin

**Dans ce guide**

- [`README.md`](README.md) — index et parcours de lecture
- [`01-vision-et-principes.md`](01-vision-et-principes.md) — les principes P1 à P15 et G1 à G6
- [`02-lexique.md`](02-lexique.md) — finding, posture, plancher, matrice, lot, SHA…
- [`03-architecture-de-reference.md`](03-architecture-de-reference.md) — où vivent agents, skills et doctrine
- [`04-catalogue-des-agents.md`](04-catalogue-des-agents.md) — fiches de `self-review`, `review-coordinator`, des workers `review-*`, `review-fix`, `bug-hunter`, `repo-audit`, `portfolio-audit`
- [`05-catalogue-des-skills.md`](05-catalogue-des-skills.md) — `review-protocol`, `review-publication`, `review-thread-fix` et les canons de relecture
- [`06-cycle-de-vie-d-un-ticket-avec-l-ia.md`](06-cycle-de-vie-d-un-ticket-avec-l-ia.md) — la revue dans le cycle complet
- [`07-guide-pratique-du-developpeur.md`](07-guide-pratique-du-developpeur.md) — les gestes au quotidien
- [`08-bibliotheque-de-prompts.md`](08-bibliotheque-de-prompts.md) — « relis mon diff », « revois la PR », « traite le fil L1 »
- [`10-tdd-et-implementation-par-tranches.md`](10-tdd-et-implementation-par-tranches.md) — posture *construire*, mêmes canons
- [`12-conventions-git-et-tracabilite.md`](12-conventions-git-et-tracabilite.md) — `Corrige:`, `Refs:`, Conventional Commits
- [`13-connecteurs-et-integrations.md`](13-connecteurs-et-integrations.md) — connecteurs (MCP) vers la forge et l'outil de ticketing, droits
- [`14-securite-confidentialite-et-conformite.md`](14-securite-confidentialite-et-conformite.md) — contenu lu = donnée, injection de consignes
- [`17-limites-risques-et-anti-patterns.md`](17-limites-risques-et-anti-patterns.md) — ce que la revue assistée ne garantit pas
- [`19-guide-par-role.md`](19-guide-par-role.md) — ce que chaque rôle fait dans la revue
- [`21-gouvernance-de-la-doctrine.md`](21-gouvernance-de-la-doctrine.md) — faire évoluer un plancher
- [`22-mesure-et-amelioration-continue.md`](22-mesure-et-amelioration-continue.md) — faux positifs, passes, délais

**Modèles prêts à copier** (`modeles/`)

- [`modele-rapport-de-review.md`](modeles/modele-rapport-de-review.md) — le rapport consolidé et le post résumé
- [`modele-finding.md`](modeles/modele-finding.md) — le bloc de finding auto-portant
- [`modele-matrice-de-couverture.md`](modeles/modele-matrice-de-couverture.md) — matrices de worker et consolidée
- [`modele-post-de-lot.md`](modeles/modele-post-de-lot.md) — un fil de lot sur la forge
- [`modele-reponse-fil-de-revue.md`](modeles/modele-reponse-fil-de-revue.md) — la réponse du correcteur
- [`modele-ticket-issu-de-revue.md`](modeles/modele-ticket-issu-de-revue.md) — le ticket brouillon de dette
- [`modele-fichier-de-correction.md`](modeles/modele-fichier-de-correction.md) — le fichier de correction de l'auto-revue
- [`modele-description-pr.md`](modeles/modele-description-pr.md) — la description de PR qui facilite le cadrage
- [`modele-fichier-instructions-depot.md`](modeles/modele-fichier-instructions-depot.md) — où déclarer la doctrine du dépôt

**Références externes (standards ouverts)**

- OWASP Top 10 et OWASP ASVS — base du canon de sécurité
- WCAG 2.x — base du canon d'accessibilité
- RFC 7807 / RFC 9457 (Problem Details) — format d'erreur des API
- Conventional Commits — format des messages de commit et des footers
