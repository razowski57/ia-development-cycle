# Modèle — Matrice de couverture

> **À qui s'adresse ce document** : aux workers de revue (et à qui écrit leur rapport à la main), au coordinateur qui consolide, et à l'architecte qui doit décider s'il fait confiance à un rapport.
> **Ce que vous saurez après l'avoir lu** : comment restituer un plancher ligne par ligne avec une preuve, distinguer `N/A` de `non concluant`, et consolider plusieurs matrices pour voir ce qui n'a pas été vérifié.
> **Temps de lecture** : 8 minutes.

## Sommaire

1. [Quand l'utiliser](#1-quand-lutiliser)
2. [Règles à respecter](#2-règles-à-respecter)
3. [Gabarit — matrice d'un worker](#3-gabarit--matrice-dun-worker)
4. [Gabarit — matrice consolidée](#4-gabarit--matrice-consolidée)
5. [Exemples remplis](#5-exemples-remplis)
6. [Adapter à votre contexte](#6-adapter-à-votre-contexte)
7. [Pour aller plus loin](#7-pour-aller-plus-loin)

**En bref** : une ligne par item du plancher, nommé en clair, avec un verdict parmi quatre et une preuve. Une ligne d'outil s'écrit « commande · résultat brut · verdict ». Un `OK` sans commande vaut `non concluant`.

---

## 1. Quand l'utiliser

- **À la fin de chaque rapport de worker** : une ligne par item du plancher de sa dimension.
- **Dans l'annexe du rapport consolidé** : la matrice agrégée (dimension × verdict), avec les lignes d'outils juxtaposées et les signalements.
- **En audit** (`repo-audit`) : les matrices alimentent les scores par catégorie et la section « Non couvert ».

---

## 2. Règles à respecter

- **Une ligne par item du plancher**, nommé **en clair** (pas de code `S1` non développé).
- **Quatre verdicts** :
  - `OK` : vérifié, rien à signaler ; dire **comment** ;
  - `finding` : renvoyer aux `DIM-n` ;
  - `N/A` : hors périmètre du diff, **avec la raison** vérifiable ;
  - `non concluant` : concerné mais non vérifié ; motif, ce qui manque, imputation (poste ou code).
- **Ligne d'outil = forme fixe** : `commande exacte` · `résultat brut` · verdict. Pas de prose.
- **Aucun `OK` vérifiable par outil sans l'outil** : sinon c'est `non concluant`.
- **Échec d'environnement** (dépendances non installées, fichier de projet introuvable, CI absente) = `non concluant`, **jamais un finding**.
- **Pipeline du SHA non terminé** : les items qui en dépendent sont `non concluant` ; si le pipeline termine avant la consolidation, citer son résultat comme preuve.
- Déclarer la **profondeur** : plancher complet sur les méthodes du périmètre, passe de signalement sur le préexistant des fichiers touchés.
- Citer les **skills appliqués**.
- Les findings de **plafond** (découverte) n'ont pas de ligne : ils sont cités sous la matrice, « hors plancher ».
- Le coordinateur **ne répare pas** une matrice défaillante : il la signale comme dimension non couverte.

Lignes attendues par worker :

| Worker | Lignes du plancher |
|---|---|
| `review-back` | build · accès aux données (requêtes en boucle, suivi, migrations) · asynchronisme et jeton d'annulation · nullité · ressources · concurrence · design de l'unité · observabilité |
| `review-front` | typage · lint · réactivité (dépendances, fermetures périmées) · effets (nettoyage, courses) · état (dont source redondante) · listes · états d'interface : divergence **et** parité (deux lignes) · formulaires · accessibilité · performance |
| `review-tests` | branches modifiées testées · filet par méthode modifiée · cas d'erreur et limites · assertions pertinentes · tests désactivés ou focalisés · test de régression · déterminisme · niveau de test · couverture des lignes modifiées (indicatif) |
| `review-security` | authentification et autorisation · autorisation par ressource · injection · secrets · frontières et validation · dépendances (CVE) et infrastructure |
| `review-architecture` | profil (étape 0) · S1 à S6 · C1 à C8 (appliquée ou `N/A` motivé) · où c'est tenu · zones grises |
| `review-integration` | contrat HTTP · messages · identité · persistance et migrations · configuration |
| `review-platform` | rendu par environnement · cohérence entre environnements · configurations dangereuses · effets au déploiement · chaîne de CI · observabilité d'exploitation |

---

## 3. Gabarit — matrice d'un worker

````markdown
### Matrice de couverture — <agent> (posture <juger|corriger|chercher>)

Skills appliqués : <liste>.
Profondeur : plancher complet sur <méthodes du périmètre> ; préexistant des fichiers touchés en passe de signalement.

| Check (plancher) | Verdict | Preuve |
|---|---|---|
| <item nommé en clair> | OK | `<commande>` · `<résultat brut>` · OK |
| <item> | OK | lecture de `<chemin>:<lignes>` : <ce qui a été constaté> |
| <item> | finding | <DIM-n>, <DIM-m> |
| <item> | N/A | <raison vérifiable : « aucun fichier X dans le diff »> |
| <item> | non concluant | `<commande>` · `<résultat brut>` · <motif> ; manque : <…> ; imputation : <poste|code> |

Hors plancher (plafond) : <DIM-n> — <sujet>.
````

---

## 4. Gabarit — matrice consolidée

````markdown
### Matrice de couverture consolidée

| Dimension | Agent | OK | finding | N/A | non concluant | Matrice auditable ? |
|---|---|---|---|---|---|---|
| Back | `review-back` | <n> | <n> | <n> | <n> | <oui | non : ce qui manque> |
| Front | `review-front` | <n> | <n> | <n> | <n> | <…> |
| Tests | `review-tests` | <n> | <n> | <n> | <n> | <…> |
| Sécurité | `review-security` | <n> | <n> | <n> | <n> | <…> |
| Architecture | `review-architecture` | <n> | <n> | <n> | <n> | <…> |
| Intégration | `review-integration` | <n> | <n> | <n> | <n> | <…> |
| Plateforme | `review-platform` | <n> | <n> | <n> | <n> | <…> |

**Lignes d'outils juxtaposées** :

| Outil | Back | Front | Tests |
|---|---|---|---|
| build / typage | `<résultat>` | `<résultat>` | — |
| tests | — | — | `<résultat>` |
| CI du SHA | `<résultat>` | `<résultat>` | `<résultat>` |

**Signalements** : <matrice non auditable, item manquant, worker sans réponse — sans réparation>.
````

---

## 5. Exemples remplis

> **Exemples fictifs** (Exemplia, produit Atlas, PR n° 42 ; résultats d'outils inventés). Les commandes sont les scripts du dépôt déclarés dans `AGENTS.md`.

### 5.1 review-back

````markdown
### Matrice de couverture — review-back (posture juger)

Skills appliqués : review-protocol, back-correctness-checklist, back-clean-code, back-architecture, observability-code.
Profondeur : plancher complet sur `ReactiverClientHandler.traiter`, `Client.effacerArchivage`, `RoutesClients.reactiver` ; reste de `RoutesClients` en passe de signalement.

| Check (plancher) | Verdict | Preuve |
|---|---|---|
| Build | OK | `./outils/build back` · `0 erreur, 0 avertissement` · OK |
| Accès aux données : requêtes en boucle, suivi, migration | OK | lecture `ReactiverClientHandler:66-80` : une lecture suivie puis un enregistrement ; aucun changement de modèle, donc pas de migration attendue |
| Asynchronisme : jeton d'annulation | finding | BACK-3 |
| Nullité | OK | client introuvable → 404, lecture `ReactiverClientHandler:68` |
| Ressources | N/A | aucune ressource à libérer manipulée dans le diff |
| Concurrence | N/A | aucun état partagé ni traitement de message dans le diff |
| Design de l'unité | OK | traitement court, une responsabilité ; la règle d'état relève d'ARCH (voir rapport architecture) |
| Observabilité | OK | journaux `reactivation.demandee` et `reactivation.client-introuvable`, identifiant seul, pas de donnée personnelle |

Hors plancher (plafond) : BACK-1 — état de l'entité après réactivation.
````

### 5.2 review-front, avec des non concluant d'environnement

````markdown
### Matrice de couverture — review-front (posture juger)

Skills appliqués : review-protocol, front-correctness-checklist, accessibility-checklist, front-performance-checklist, front-clean-code.
Profondeur : plancher complet sur `ModaleReactivation` et `reactivation-client` ; fiche client en passe de signalement.

| Check (plancher) | Verdict | Preuve |
|---|---|---|
| Typage | non concluant | `./outils/typecheck front/modules/clients` · `exit 1 — module introuvable : @atlas/socle` · dépendances non installées ; manque : installation ; imputation : poste |
| Lint | non concluant | `./outils/lint front/modules/clients` · `exit 2 — extension introuvable` · même cause ; imputation : poste |
| Réactivité : dépendances, fermetures périmées | OK | lecture `ModaleReactivation:20-45` : un seul rappel mémorisé, dépendances complètes |
| Effets : nettoyage, courses | N/A | aucun effet ajouté |
| État : source de données redondante | OK | un seul appel ajouté (`POST …/reactivation`) ; la fiche est rafraîchie par l'invalidation du cache existant |
| États d'interface : divergence | finding | FRONT-2 |
| États d'interface : parité de rendu | non concluant | branches comparées (`ModaleReactivation:52` contre composant de champ) ; rendu non constaté ; manque : écran lancé ou capture |
| Formulaires : état de soumission | finding | FRONT-4 |
| Accessibilité | OK | bouton et modale nommés (`aria`), focus renvoyé au bouton à la fermeture, lecture `ModaleReactivation:12-30` |
| Performance | N/A | aucun nouveau paquet, aucune image, composant chargé avec la fiche existante |
````

### 5.3 review-tests

````markdown
### Matrice de couverture — review-tests (posture juger)

Skills appliqués : review-protocol, test-coverage-checklist, back-testing, front-testing.

| Check (plancher) | Verdict | Preuve |
|---|---|---|
| Branches modifiées testées | finding | TEST-1 (branche « client non archivé ») |
| Filet par méthode modifiée | OK | `ReactiverClientHandler.traiter` couvert par `ReactiverClientHandlerTests` (3 cas) |
| Cas d'erreur et limites | OK | client introuvable testé (`ReactiverClientHandlerTests:40`) |
| Assertions pertinentes | OK | assertions sur le statut **et** les champs de l'entité |
| Tests désactivés ou focalisés | OK | `./outils/tests-desactives back/clients front/modules/clients` · `0 occurrence` · OK |
| Test de régression | N/A | la PR n'est pas un correctif de bug |
| Déterminisme | OK | horloge injectée (`HorlogeFixe`) dans les nouveaux tests |
| Exécution | OK | `./outils/test back/clients` · `212/212` · OK |
| Couverture des lignes modifiées | OK (indicatif) | `./outils/test back/clients --couverture` · `87,5 % des lignes modifiées` · indicatif |
| Tests front | non concluant | `./outils/test front/modules/clients` · `exit 1 — dépendances absentes` ; imputation : poste |

Passe de signalement : TEST-2 (préexistant, ⚪ suggestion).
````

### 5.4 Consolidée

````markdown
### Matrice de couverture consolidée

| Dimension | Agent | OK | finding | N/A | non concluant | Matrice auditable ? |
|---|---|---|---|---|---|---|
| Back | `review-back` | 5 | 1 | 2 | 0 | oui |
| Front | `review-front` | 2 | 2 | 2 | 3 | oui |
| Tests | `review-tests` | 7 | 1 | 1 | 1 | oui |
| Sécurité | `review-security` | 4 | 1 | 1 | 0 | oui |
| Architecture | `review-architecture` | 9 | 2 | 5 | 0 | oui |
| Intégration | `review-integration` | 1 | 1 | 3 | 0 | oui |
| Plateforme | — | — | — | — | — | non lancé : aucun manifest dans le diff |

**Lignes d'outils juxtaposées** :

| Outil | Back | Front | Tests |
|---|---|---|---|
| build / typage | `0 erreur` | `non concluant (poste)` | — |
| tests | — | — | back `212/212` ; front `non concluant (poste)` |
| CI du SHA `a1b2c3d` | vert | vert | vert |

**Signalements** : la dimension front n'a pas pu lancer typage, lint ni tests (environnement d'exécution sans dépendances) ; son verdict sur la réactivité repose sur la lecture. La CI du SHA, verte, fait foi pour ces outils (P14).
````

---

## 6. Adapter à votre contexte

- **Planchers propres** : les lignes ci-dessus sont un point de départ. Chaque entreprise les ajuste dans ses canons (dépôt de doctrine), et la matrice suit le canon, jamais l'inverse.
- **Pas de scripts enveloppes** : citez la commande native complète, avec ses options ; la règle « rejouable par un tiers » reste la même.
- **Contexte régulé** : conservez les matrices complètes avec le rapport persisté ; elles sont la preuve que la revue a eu lieu et de ce qu'elle a couvert.
- **Petite équipe** : une matrice par dimension lancée reste obligatoire ; c'est le nombre de dimensions qu'on réduit, pas la restitution.

---

## 7. Pour aller plus loin

- [`../09-revue-de-code-assistee.md`](../09-revue-de-code-assistee.md) — § 9 (plancher, plafond et preuves) et § 10 (matrice)
- [`modele-rapport-de-review.md`](modele-rapport-de-review.md) — où la matrice consolidée s'insère
- [`../05-catalogue-des-skills.md`](../05-catalogue-des-skills.md) — les canons de relecture qui définissent les planchers
