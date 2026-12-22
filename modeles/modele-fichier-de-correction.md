# Modèle — Fichier de correction de l'auto-revue

> **À qui s'adresse ce document** : au développeur ou à la développeuse qui lance `self-review` avant d'ouvrir sa PR, et à l'agent qui applique les corrections dans la foulée.
> **Ce que vous saurez après l'avoir lu** : pourquoi la mise en œuvre de l'auto-revue vit dans un fichier séparé, ce qu'il contient, et pourquoi il ne doit jamais être commité ni appliqué sur un autre état.
> **Temps de lecture** : 5 minutes.

## Sommaire

1. [Quand l'utiliser](#1-quand-lutiliser)
2. [Règles à respecter](#2-règles-à-respecter)
3. [Le gabarit](#3-le-gabarit)
4. [Exemple rempli](#4-exemple-rempli)
5. [Adapter à votre contexte](#5-adapter-à-votre-contexte)
6. [Pour aller plus loin](#6-pour-aller-plus-loin)

**En bref** : le rapport d'auto-revue garde le verdict et l'arbitrage ; la mise en œuvre part dans un fichier temporaire, daté du SHA sur lequel il a été calculé, qui liste les corrections applicables, les barrières, et ce qui reste à décider par l'humain.

---

## 1. Quand l'utiliser

- En **auto-revue** uniquement (`self-review`, posture `corriger`).
- Le destinataire est l'agent qui corrigera **dans la minute** ; la personne qui décide a quelques secondes pour valider.
- Pour la revue formelle, la mise en œuvre voyage dans le [post de lot](modele-post-de-lot.md) ; pour la dette, dans le [ticket](modele-ticket-issu-de-revue.md).

---

## 2. Règles à respecter

- **En tête : le SHA** sur lequel le fichier a été calculé, et l'état de l'arbre (fichiers non commités). Appliqué à un autre état, le fichier devient **dangereux**, pas seulement périmé.
- **Jamais commité.** Il vit dans un dossier temporaire de la session (hors du dépôt, ou dans un chemin ignoré par git), et se supprime après usage.
- **Ordre** : numéroter quand une correction en prépare une autre ; sinon chaque item est **applicable et annulable seul**, comme un commit atomique.
- Chaque item porte **les options écartées, en une ligne** : pas pour délibérer, pour **poser des barrières**.
- **Seulement les findings d'origine `périmètre`.** Le préexistant va dans la « dette relevée » du rapport. Exception : du code nouveau qui appelle du code défectueux est `périmètre`.
- **Pas de changement de comportement métier** sans accord explicite : ces items vont dans « À décider ».
- Les sujets des dimensions non couvertes par l'auto-revue (sécurité, architecture, intégration) sont **signalés** pour la revue formelle, pas traités.
- Après application : relancer build, tests, vérification de types et lint ; une correction qui casse un test est **annulée** et remontée en « À décider ».
- Les tests attendus suivent le TDD (P7) quand la correction change un comportement.

---

## 3. Le gabarit

````markdown
# Fichier de correction — auto-revue <branche>

**Calculé sur** : arbre de travail local, base `<sha>` (`<branche>`), <N> fichiers non commités, le <AAAA-MM-JJ HH:MM>.
**Ne pas commiter. Ne pas appliquer sur un autre état.**
**Ordre** : <« items indépendants » | « appliquer A1 avant A2 »>

## A1 — <titre>   (base <sha>)
Finding : <DIM-n> · <sévérité> · `<chemin>:<ligne>`
Retenu : <option> — <raison en une phrase>
Écarté, ne pas y revenir : <option> (<raison>) · <option> (<raison>)
Fichiers : <…>
Invariant : <…>
Ne pas toucher : <…>
Tests : <…>
Ce qui invaliderait : <…>

## A2 — <titre>   (base <sha>)
…

## À décider par l'humain (non appliqué)
- <DIM-n> — <changement de comportement ou choix de conception> : <options, Pour / Contre, recommandation>

## Signalé pour la revue formelle (non traité)
- <dimension> — <sujet croisé en passant>

## Vérification après application
- `<commande>` · `<résultat attendu>`
````

---

## 4. Exemple rempli

> **Exemple fictif** (Exemplia, produit Atlas, branche de PROJ-123 ; SHA inventé).

````markdown
# Fichier de correction — auto-revue feat/PROJ-123-reactivation-client

**Calculé sur** : arbre de travail local, base `9a8b7c6` (`feat/PROJ-123-reactivation-client`), 2 fichiers non commités, le 2026-03-09 16:40.
**Ne pas commiter. Ne pas appliquer sur un autre état.**
**Ordre** : items indépendants.

## A1 — Documentation manquante sur le traitement de réactivation   (base 9a8b7c6)
Finding : BACK-2 · 🟡 mineur · `back/clients/application/ReactiverClientHandler:16`
Retenu : documenter la classe (rôle, erreurs rendues 404 et 409, ticket) sur le modèle de `ArchiverClientHandler` — convention de la section « Code » d'`AGENTS.md`.
Écarté, ne pas y revenir : commentaire libre en ligne (non exploité par la documentation générée) · documenter seulement la méthode `traiter` (les traitements voisins documentent la classe).
Fichiers : `back/clients/application/ReactiverClientHandler`
Invariant : la documentation dit les erreurs réellement rendues, pas plus.
Ne pas toucher : le corps de la méthode.
Tests : `./outils/build back` sans avertissement de documentation.
Ce qui invaliderait : aucun.

## A2 — Clé de traduction manquante du bouton « Réactiver »   (base 9a8b7c6)
Finding : FRONT-1 · 🟡 mineur · `front/modules/clients/ecrans/ModaleReactivation:61`
Retenu : ajouter `clients.reactivation.confirmer` aux fichiers de traduction du module, sur le modèle de `clients.archivage.confirmer`.
Écarté, ne pas y revenir : libellé en dur dans le composant (convention de traduction du module).
Fichiers : fichiers de traduction du module clients, `ModaleReactivation`
Invariant : aucune chaîne visible en dur.
Ne pas toucher : les clés existantes.
Tests : le test du composant trouve le bouton par son nom accessible traduit.
Ce qui invaliderait : aucun.

## À décider par l'humain (non appliqué)
- BACK-4 — Le 409 renvoyé pour un client actif réutilise le code `CLIENT_DEJA_ARCHIVE`, qui dit l'inverse. Options : 1. nouveau code `CLIENT_NON_ARCHIVE` — Pour : message exact · Contre : nouveau code d'erreur à documenter dans le contrat OpenAPI ; 2. garder le code existant — Pour : aucun changement · Contre : message trompeur pour l'écran et les journaux. Recommandation : 1.

## Signalé pour la revue formelle (non traité)
- Sécurité — la route `POST /clients/{id}/reactivation` n'a pas de règle d'autorisation explicite (`back/clients/api/RoutesClients:188`).

## Vérification après application
- `./outils/build back` · `0 erreur, 0 avertissement`
- `./outils/test back/clients` · suite verte
- `./outils/typecheck front/modules/clients` · `0 erreur`
- `./outils/test front/modules/clients` · suite verte
````

---

## 5. Adapter à votre contexte

- **Harnais sans dossier temporaire de session** : utilisez un dossier du dépôt ignoré par git (par exemple `.revue-locale/`), déclaré dans `.gitignore` et dans le fichier d'instructions du dépôt.
- **Auto-revue sans application automatique** : le fichier sert alors de liste de travail pour l'humain ; gardez le même format, il reste lisible.
- **Équipe qui veut tout valider** : passez tous les items en « À décider » ; l'agent n'applique qu'après accord item par item. Plus lent, mais utile au démarrage.

---

## 6. Pour aller plus loin

- [`../09-revue-de-code-assistee.md`](../09-revue-de-code-assistee.md) — § 2.2 (l'auto-revue), § 4.4 (exception locale), § 13.8 (projections)
- [`../07-guide-pratique-du-developpeur.md`](../07-guide-pratique-du-developpeur.md) — quand lancer `self-review`
- [`../10-tdd-et-implementation-par-tranches.md`](../10-tdd-et-implementation-par-tranches.md) — les tranches et le test d'abord
