# Modèle — Rapport de revue consolidé

> **À qui s'adresse ce document** : à l'architecte ou au tech lead qui relit, complète ou publie un rapport produit par `review-coordinator` (ou par une campagne `bug-hunter` / `repo-audit`) ; à toute personne qui rédige un rapport de revue à la main dans le même format.
> **Ce que vous saurez après l'avoir lu** : l'ordre fixe d'un rapport, ce que chaque section doit contenir, et comment vérifier qu'un rapport reçu est complet.
> **Temps de lecture** : 10 minutes.

## Sommaire

1. [Quand l'utiliser](#1-quand-lutiliser)
2. [Règles à respecter](#2-règles-à-respecter)
3. [Le gabarit](#3-le-gabarit)
4. [Exemple rempli](#4-exemple-rempli)
5. [Checklist de relecture d'un rapport](#5-checklist-de-relecture-dun-rapport)
6. [Adapter à votre contexte](#6-adapter-à-votre-contexte)
7. [Pour aller plus loin](#7-pour-aller-plus-loin)

**En bref** : un rapport s'ouvre sur l'état revu (SHA), décide en un bandeau (prose + tableau), explique en quelques paragraphes ce qui arrive à quelqu'un, puis détaille les findings en trois sections (In-scope, Out-scope, Transverse), précédées d'un index. Les annexes rendent la revue vérifiable.

---

## 1. Quand l'utiliser

| Situation | Forme du rapport |
|---|---|
| Revue formelle de PR | le rapport devient le **post résumé** sur la forge (non bloquant), **sans** les contrats de mise en œuvre (ils vont dans les posts de lots) |
| Re-review (passe 2 et suivantes) | même gabarit, plus une section « Traçabilité de la passe précédente » ; identifiants préfixés `P2-` |
| Campagne ou audit avec outil de ticketing | section In-scope vide ; les contrats vont dans les tickets brouillons |
| Campagne ou audit sans outil de ticketing | rapport **persisté** dans `docs/audits/` ou `docs/reviews/`, contrats **inclus**, colonne **Statut** par finding |
| Auto-revue | rapport court (verdict, synthèse, arbitrages) ; la mise en œuvre part dans le [fichier de correction](modele-fichier-de-correction.md) |

---

## 2. Règles à respecter

- **Ordre fixe** : état revu → profil → verdict → ce qui compte → findings (index + 3 sections) → zones grises → où c'est bien tenu → annexes.
- **L'humain doit pouvoir s'arrêter après le verdict.** S'il ne suffit pas à décider, il est mal écrit.
- **Verdict = bandeau** : 2 ou 3 lignes de prose (mergeable ou non, ce qui bloque, ce qui n'arrivera pas) **et** le tableau sévérité × section. Ni l'un sans l'autre.
- **Ce qui compte** : un paragraphe par conséquence, ouvert par une phrase en gras qui suffit seule, fermé par le renvoi `(DIM-n)`. On dit ce qui arrive à quelqu'un, pas le mécanisme.
- **Trois sections** : In-scope (`périmètre`), Out-scope (`préexistant` + `externe`), Transverse (sujet commun à toute l'application, quelle que soit l'origine). Un finding dans **une seule** section. Tri par sévérité décroissante, puis ancrage.
- **Index** dans l'ordre exact des blocs ; les **blocs font foi**.
- **Une convergence** apparaît comme **un** bloc, qui cite les identifiants convergents ; elle compte pour un dans le tableau du verdict.
- **Sévérité** : uniquement 🔴 bloquant · 🟠 majeur · 🟡 mineur · ⚪ suggestion, toujours pastille **et** mot.
- **Identifiants** `DIM-n` des workers, **jamais renumérotés**.
- **Glossaire des agents** restreint aux agents réellement lancés.
- **Doctrine consultée** famille par famille, même quand rien n'a été trouvé.
- **Mode dégradé** (délégation impossible) déclaré dans l'en-tête, avant le premier finding.

---

## 3. Le gabarit

````markdown
> Ce post est informatif : aucune action n'est attendue ici ; les actions demandées sont dans les fils de lots qui suivent.
<!-- Phrase à garder uniquement pour le post résumé d'une PR. -->

# Revue — PR <numéro> · <titre court> (<ticket>)

**État revu** — `origin/<branche>` à `<sha>`, récupéré le <AAAA-MM-JJ>. Base `<branche cible>` à `<sha base>`.
<!-- Si l'arbre local diverge : « N fichiers modifiés localement ne sont pas dans ce périmètre ». -->
<!-- En auto-revue : « arbre de travail local sur <sha>, N fichiers non commités ». -->
<!-- Passe suivante : « Passe <n>. Passe précédente sur <sha> ». -->
<!-- Mode dégradé : ce qui est préservé, ce qui est perdu, comment rétablir le mode nominal. -->

**Profil** — <motifs reconnus, avec leurs signaux cités>. **Écartés** : <familles écartées, avec motif>.
*Si l'un de ces choix est faux, dites-le : la liste des règles appliquées et écartées est en annexe, et les findings correspondants tombent.*

## Verdict

> **<⛔ Non mergeable | ✅ Mergeable>** — <ce qui bloque, avec les DIM-n> ; <ce qui se corrige dans la PR> ; <dette relevée, ce qui n'arrivera pas>.
>
> | | 🔴 bloquant | 🟠 majeur | 🟡 mineur | ⚪ suggestion |
> |---|---|---|---|---|
> | In-scope | <n> | <n> | <n> | <n> |
> | Out-scope | <n> | <n> | <n> | <n> |
> | Transverse | <n> | <n> | <n> | <n> |

## Ce qui compte

**<Phrase-conséquence qui suffit si on ne lit qu'elle.>** <2 ou 3 phrases : ce qui arrive à quelqu'un, sans mécanisme.> (<DIM-n>)

**<Deuxième conséquence.>** <…> (<DIM-n>)

**<Ce qui n'arrivera pas.>** <ex. « Rien d'exploitable côté préexistant. »>

## Findings

| ID | Sévérité | Titre | Où | Origine | Stack |
|---|---|---|---|---|---|
| <DIM-n> | <🔴 bloquant> | <titre> | `<chemin>:<ligne>` | <périmètre> | <back> |

### In-scope

<!-- Un bloc par finding, au format de modele-finding.md. En post résumé de PR : sans la partie « Mise en œuvre ». -->

### Out-scope (dette relevée)

<!-- Blocs préexistant et externe. Chaque préexistant renvoie à son ticket brouillon ; chaque externe à son destinataire pressenti. -->

### Transverse

<!-- Socle partagé, intergiciel, contrats entre stacks, quelle que soit l'origine. -->

## Zones grises

**Z1 · <sujet>** — <tranché par `<chemin>` (<date>), au motif que <motif> | aucune décision trouvée>. <Ce qui a changé depuis.> **Ce n'est pas un finding** : <qui peut trancher ou rouvrir, ce que coûterait de maintenir>.

## Où c'est bien tenu

- <exemple précis, avec `fichier:ligne`, de ce qui est bon dans ce dépôt>
- <…>

## Annexes

### Glossaire des agents

| Préfixe | Agent | Ce qu'il vérifie | Sévérité calibrée par |
|---|---|---|---|
| <BACK> | `review-back` | <…> | <…> |

### Règles appliquées et écartées

| Famille | Statut | Signal ou motif |
|---|---|---|
| <C1 Domaine riche> | <appliquée / écartée> | <signal cité / motif> |

### Doctrine consultée

| Famille | Sources ouvertes | Écrits cités |
|---|---|---|
| Décisions (ADR) | <…> | <…> |
| Spécifications | <…> | <…> |
| Conventions | <…> | <…> |
| Ticket et pages | <…> | <…> |
| Messages de commit | `git log <base>..<head>` | <…> |

### Matrice de couverture consolidée

<!-- Voir modele-matrice-de-couverture.md. Signaler toute matrice de worker non auditable, sans la réparer. -->

### Non couvert

- <dimension non lancée ou item non concluant, et pourquoi>

### Lots proposés

| Lot | Intitulé | Findings | Ordre |
|---|---|---|---|
| L1 | <…> | <…> | <…> |

### Tickets brouillons (dette relevée)

<!-- Un brouillon par finding préexistant, au format de modele-ticket-issu-de-revue.md. Rien n'est créé sans go. -->
````

---

## 4. Exemple rempli

> **Exemple fictif** (Exemplia, produit Atlas). Les blocs de findings sont abrégés ; leur forme complète est dans [`modele-finding.md`](modele-finding.md).

````markdown
> Ce post est informatif : aucune action n'est attendue ici ; les actions demandées sont dans les fils de lots qui suivent.

# Revue — PR 42 · Réactivation d'un client archivé (PROJ-123)

**État revu** — `origin/feat/PROJ-123-reactivation-client` à `a1b2c3d`, récupéré le 2026-03-10. Base `main` à `f0e1d2c`.

**Profil** — couches (dossiers `domaine` / `application` / `infrastructure` / `api` dans `back/clients`), séparation commandes / lectures (CQRS : un traitement par commande), règles d'état portées par les entités (`Client.tenterArchivage`, ADR 0007), modules front (`front/modules/clients`). **Écartés** : messagerie (aucun message touché), multi-locataire (aucun filtre de locataire dans le périmètre).
*Si l'un de ces choix est faux, dites-le : la liste des règles appliquées et écartées est en annexe, et les findings correspondants tombent.*

## Verdict

> **⛔ Non mergeable** — BACK-1 (la réactivation ne réactive pas) bloque. SEC-1, INT-1, FRONT-2 et TEST-1 se corrigent dans la PR. Un sujet transverse (ARCH-6) et une dette de test (TEST-2) sont relevés, tickets proposés en annexe ; rien d'exploitable côté préexistant.
>
> | | 🔴 bloquant | 🟠 majeur | 🟡 mineur | ⚪ suggestion |
> |---|---|---|---|---|
> | In-scope | **1** | 4 | 2 | — |
> | Out-scope | — | — | — | 1 |
> | Transverse | — | 1 | — | — |

## Ce qui compte

**Un client réactivé reste considéré comme archivé.** L'écran affiche le succès, mais le client reste dans la liste des archivés et ne peut plus être archivé à nouveau. Rien n'est perdu en base, mais la fonctionnalité ne fonctionne dans aucun cas. (BACK-1, convergence avec ARCH-2)

**N'importe quel utilisateur connecté peut réactiver un client.** Le bouton est masqué aux personnes sans droit, mais l'API ne vérifie aucun rôle. (SEC-1)

**Saisir une date d'effet fait échouer la réactivation.** L'écran envoie une date avec heure, l'API attend une date seule et refuse la demande. (INT-1)

**Rien n'est exploitable dans le code préexistant relu.**

## Findings

| ID | Sévérité | Titre | Où | Origine | Stack |
|---|---|---|---|---|---|
| BACK-1 | 🔴 bloquant | La réactivation répond « succès » mais le client reste archivé (convergence ARCH-2) | `back/clients/application/ReactiverClientHandler:75` | périmètre | back |
| SEC-1 | 🟠 majeur | La route de réactivation n'a pas de règle d'autorisation | `back/clients/api/RoutesClients:188` | périmètre | back |
| INT-1 | 🟠 majeur | La date d'effet n'a pas le même format des deux côtés | `front/modules/clients/appels/reactivation-client:34` | périmètre | front |
| FRONT-2 | 🟠 majeur · à vérifier | L'erreur de la modale est dessinée à côté du composant de champ | `front/modules/clients/ecrans/ModaleReactivation:52` | périmètre | front |
| TEST-1 | 🟠 majeur | Le refus de réactiver un client actif n'est pas testé | `back/clients/application/ReactiverClientHandler:71` | périmètre | back |
| BACK-3 | 🟡 mineur | Le jeton d'annulation n'atteint pas la lecture de l'auteur | `back/clients/application/ReactiverClientHandler:81` | périmètre | back |
| FRONT-4 | 🟡 mineur | Le bouton reste actif pendant l'envoi | `front/modules/clients/ecrans/ModaleReactivation:61` | périmètre | front |
| TEST-2 | ⚪ suggestion | Le test d'archivage n'a pas de cas « client inconnu » | `back/clients/tests/ArchiverClientHandlerTests:40` | préexistant | back |
| ARCH-6 | 🟠 majeur | Le client HTTP commun ne transmet pas le code d'erreur aux écrans | `front/socle/http/client-http:118` | préexistant | front |

### In-scope

### 🔴 BACK-1 — La réactivation répond « succès » mais le client reste archivé (bloquant · périmètre)
<!-- bloc complet : voir modele-finding.md, § 5.1 -->

### 🟠 SEC-1 — La route de réactivation n'a pas de règle d'autorisation (majeur · périmètre)
…

### Out-scope (dette relevée)

### ⚪ TEST-2 — Le test d'archivage n'a pas de cas « client inconnu » (suggestion · préexistant)
…  Ticket brouillon : annexe, T1.

### Transverse

### 🟠 ARCH-6 — Le client HTTP commun ne transmet pas le code d'erreur aux écrans (majeur · préexistant)
…  Ticket brouillon : annexe, T2.

## Zones grises

**Z1 · Historique du dernier archivage après réactivation** — aucune décision trouvée (ni dans `docs/specs/functional/clients-archivage.md`, ni dans PROJ-123). La PR efface les quatre champs ; une alternative serait de les historiser. **Ce n'est pas un finding** : la question appartient à la PO.

## Où c'est bien tenu

- La modale réutilise le composant de confirmation du design system, sans le recopier (`front/modules/clients/ecrans/ModaleReactivation:12`).
- Les journaux du traitement suivent le motif du module (`reactivation.demandee`, `reactivation.client-introuvable`), avec l'identifiant seul, sans donnée personnelle.

## Annexes

### Glossaire des agents

| Préfixe | Agent | Ce qu'il vérifie | Sévérité calibrée par |
|---|---|---|---|
| BACK | `review-back` | Correctness back, conventions, observabilité | correction et impact fonctionnel |
| FRONT | `review-front` | Correctness front, accessibilité, performance | correction et impact utilisateur |
| TEST | `review-tests` | Couverture des comportements modifiés | comportement non couvert |
| SEC | `review-security` | Autorisation, injection, secrets, dépendances | exploitabilité |
| ARCH | `review-architecture` | Frontières, placement des règles, cohérence | violation contre érosion |
| INT | `review-integration` | Contrat HTTP back ↔ front | rupture de contrat |

### Règles appliquées et écartées

| Famille | Statut | Signal ou motif |
|---|---|---|
| C1 Domaine riche | appliquée | ADR 0007 ; méthode `Client.tenterArchivage` |
| C3 Couches | appliquée | dossiers `domaine` / `application` / `infrastructure` / `api` |
| C5 CQRS | appliquée | un traitement par commande |
| C6 Messagerie | écartée | aucun message produit ni consommé dans le diff |
| C7 Multi-locataire | écartée | aucun filtre de locataire dans le périmètre |

### Doctrine consultée

| Famille | Sources ouvertes | Écrits cités |
|---|---|---|
| Décisions (ADR) | `docs/adr/` (titres) | `0007-regles-d-etat-dans-les-entites.md` |
| Spécifications | `docs/specs/functional/` (titres), `docs/specs/technical/openapi.yaml` | `clients-archivage.md` (rien sur la réactivation) ; contrat de la route |
| Conventions | `AGENTS.md` | sections « Code » et « Tests » |
| Ticket et pages | PROJ-123 (lecture seule) | critères d'acceptation 1 à 3 |
| Messages de commit | `git log f0e1d2c..a1b2c3d` (6 commits) | aucun arbitrage écrit |

### Non couvert

- Plateforme : aucun manifest ni fichier de CI dans le diff (`review-platform` non lancé).
- Parité de rendu de la modale : `non concluant` (écran non lancé), voir FRONT-2.

### Lots proposés

| Lot | Intitulé | Findings | Ordre |
|---|---|---|---|
| L1 | La réactivation passe par l'entité | BACK-1, ARCH-2, BACK-3, TEST-1 | 1 |
| L2 | La route décide de l'autorisation | SEC-1 | 2 |
| L3 | La date d'effet a le même format des deux côtés | INT-1, FRONT-2, FRONT-4 | 3 (après L1) |
````

---

## 5. Checklist de relecture d'un rapport

- [ ] L'état revu (SHA, base) est en première ligne ; le mode dégradé éventuel est déclaré.
- [ ] Le profil cite des signaux ; les familles écartées sont listées.
- [ ] Le verdict a une prose **et** un tableau, cohérents entre eux et avec l'index.
- [ ] Chaque paragraphe de « Ce qui compte » se lit seul et renvoie à un `DIM-n`.
- [ ] Chaque finding est dans une seule section ; le tri est respecté.
- [ ] Chaque finding a ancrage, sévérité (pastille + mot), origine prouvée, stack.
- [ ] Les majeurs et bloquants ont options et retenu (et, hors post résumé, contrat de mise en œuvre).
- [ ] Il y a au moins une zone grise ou une section « bien tenu » sur un périmètre non trivial.
- [ ] Le glossaire ne liste que les agents lancés ; la doctrine consultée couvre les cinq familles.
- [ ] La matrice consolidée est présente ; les matrices défaillantes sont signalées, pas réparées.

---

## 6. Adapter à votre contexte

- **Petite équipe** : le tableau du verdict et l'index peuvent suffire pour une PR courte ; gardez néanmoins l'état revu, l'origine et la sévérité.
- **Contexte régulé** : persistez chaque rapport dans `docs/reviews/`, ajoutez un tableau « Informations » (dépôt, date, version de la doctrine épinglée, personnes ayant donné les go) et gardez les contrats dans le rapport.
- **Audit sans outil de ticketing** : ajoutez une colonne **Statut** à l'index (`ouvert` / `traité (<commit>)` / `assumé (<raison>)` / `caduc (<pourquoi>)`) et mettez-la à jour à chaque correction.
- **Autre langue de travail** : traduisez une fois les mots de sévérité, d'origine et de section dans la doctrine, puis tenez-vous-y.

---

## 7. Pour aller plus loin

- [`../09-revue-de-code-assistee.md`](../09-revue-de-code-assistee.md) — § 13 (le rapport final) et § 15 (publication)
- [`modele-finding.md`](modele-finding.md), [`modele-matrice-de-couverture.md`](modele-matrice-de-couverture.md), [`modele-post-de-lot.md`](modele-post-de-lot.md), [`modele-ticket-issu-de-revue.md`](modele-ticket-issu-de-revue.md)
- [`../05-catalogue-des-skills.md`](../05-catalogue-des-skills.md) — skills `review-protocol` et `review-publication`
