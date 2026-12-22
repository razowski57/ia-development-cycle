# Modèle — Ticket brouillon issu d'une revue ou d'une campagne

> **À qui s'adresse ce document** : à l'architecte qui valide la création de tickets de dette ; à la PO, au BA ou au développeur qui raffine un ticket étiqueté `issu-de-revue` ; aux agents `review-coordinator`, `bug-hunter` et `repo-audit` qui rédigent les brouillons.
> **Ce que vous saurez après l'avoir lu** : ce qu'un ticket issu de revue doit porter pour être exécutable des semaines plus tard, comment éviter les doublons, et comment les étiquettes servent à mesurer.
> **Temps de lecture** : 7 minutes.

## Sommaire

1. [Quand l'utiliser](#1-quand-lutiliser)
2. [Règles à respecter](#2-règles-à-respecter)
3. [Le gabarit](#3-le-gabarit)
4. [Exemple rempli](#4-exemple-rempli)
5. [Adapter à votre contexte](#5-adapter-à-votre-contexte)
6. [Pour aller plus loin](#6-pour-aller-plus-loin)

**En bref** : un brouillon par finding préexistant, ouvert par le marqueur « à raffiner », qui commence par « re-vérifier à HEAD » et porte l'arbitrage et la mise en œuvre. Création sur go explicite, après recherche de doublons, avec l'étiquette `issu-de-revue`.

---

## 1. Quand l'utiliser

- Pour chaque finding **`préexistant`** relevé par une revue de PR (sections Out-scope et Transverse).
- Pour chaque finding retenu d'une campagne `bug-hunter` (après contre-vérification) ou d'un audit `repo-audit` / `portfolio-audit`.
- **Pas** pour un finding `externe` : il devient une ligne « à adresser à <destinataire> » transmise par un humain.
- **Pas** pour un finding `périmètre` : il se corrige dans la PR, en lot.

Le brouillon est **proposé**, jamais créé sans **go explicite** (P1, P13). La création est faite par un humain, ou par une action distincte déclenchée par lui qui ne reçoit que le texte validé.

---

## 2. Règles à respecter

- **Première ligne du corps = marqueur de raffinement**, mot pour mot : « ⚠️ À raffiner avant d'entrer au backlog — ticket généré depuis une revue : re-vérifier le finding à HEAD, estimer, préciser le périmètre. »
- **Première étape de travail = re-vérifier que le finding tient encore à HEAD** : le code aura bougé.
- Le corps porte **l'arbitrage et la mise en œuvre** : le ticket sera exécuté sans le rapport sous les yeux.
- Pour une campagne : un **scénario de reproduction** (séquence, données, conditions).
- **Étiquette** `issu-de-revue` à la création ; après vérification humaine, `issu-de-revue/confirmé` ou `issu-de-revue/faux-positif`.
- **Recherche de doublons au moment du go** (étiquette, mots du titre, ancrage) :
  - périmètre identique → **pas de création**, référence au ticket existant ;
  - périmètre différent → création **et référencement mutuel** ;
  - outil de ticketing injoignable → création **reportée**, pas faite en aveugle ;
  - la recherche et son résultat sont **écrits dans le ticket**.
- Un **bloquant préexistant** hors sécurité : ticket **immédiat**, priorité à fixer par la PO avec l'architecte. Un bloquant de sécurité préexistant bloque la PR en plus.
- En audit, la **granularité** (par finding, par axe, par module) est proposée par l'agent et tranchée par l'architecte.

---

## 3. Le gabarit

````markdown
**Titre** : [<DIM-n>] <titre en langage naturel>
**Type** : <Bug | Tâche technique>   **Étiquettes** : `issu-de-revue`   **Lien** : <PR / rapport source>

---

⚠️ À raffiner avant d'entrer au backlog — ticket généré depuis une revue : re-vérifier le finding à HEAD, estimer, préciser le périmètre.

## Origine

- Source : <revue de la PR <n> | campagne bug-hunter du <date> | audit repo-audit du <date>>
- État relu : `<sha>` (<branche>), le <AAAA-MM-JJ>
- Finding : <DIM-n> · <🟠 majeur> · origine `préexistant` (preuve : <git blame …>) · stack `<back|front|plateforme|transverse>`
- Ancrage : `<chemin>:<ligne>` (+ <autres sites>)

## Étape 0 — Re-vérifier à HEAD

Avant toute estimation : vérifier sur la branche principale à jour que le constat tient encore.
Méthode : <commande, test, lecture précise>.
Si le finding est caduc : fermer le ticket en le disant, et poser `issu-de-revue/faux-positif` ou noter « caduc (<pourquoi>) ».

## Le fait

<Une phrase vérifiable.>

```<langage ou text>
<extrait minimal>
```

## Scénario et conséquence

<Séquence, données, conditions ; ce qui arrive à quelqu'un.>

## Arbitrage

1 — <option> — Pour : <…> · Contre : <…> · Coût : <…>
2 — <option> — Pour : <…> · Contre : <…> · Coût : <…>
3 — Ne rien faire — Pour : <…> · Contre : <…> · Coût : <…>

**Retenu (proposition)** : option <N> — <raison>.

## Mise en œuvre

- Fichiers : <…>
- Écarté, ne pas y revenir : <…>
- Invariant à préserver : <…>
- Ne pas toucher : <…>
- Tests : <…, dont le test qui échoue avant la correction>
- Ce qui invaliderait ce choix : <…>

## Recherche de doublons (au moment de la création)

- Recherche : <étiquette `issu-de-revue` + mots du titre + ancrage>
- Résultat : <aucun ticket | <ticket> à périmètre identique → pas de création | <ticket> à périmètre différent → créé et référencé mutuellement>
````

---

## 4. Exemple rempli

> **Exemple fictif** (Exemplia, produit Atlas, PR n° 42, finding ARCH-6). Les chemins et les tickets PROJ-97 et PROJ-140 sont inventés.

````markdown
**Titre** : [ARCH-6] Le client HTTP commun ne transmet pas le code d'erreur aux écrans
**Type** : Tâche technique   **Étiquettes** : `issu-de-revue`   **Lien** : PR 42 (post résumé, section Transverse)

---

⚠️ À raffiner avant d'entrer au backlog — ticket généré depuis une revue : re-vérifier le finding à HEAD, estimer, préciser le périmètre.

## Origine

- Source : revue de la PR 42 (PROJ-123)
- État relu : `a1b2c3d` (`feat/PROJ-123-reactivation-client`), le 2026-03-10
- Finding : ARCH-6 · 🟠 majeur · origine `préexistant` (preuve : `git blame` — lignes inchangées depuis plusieurs mois, hors du diff) · stack `front`
- Ancrage : `front/socle/http/client-http:118`

## Étape 0 — Re-vérifier à HEAD

Sur `main` à jour : vérifier que l'erreur levée par le client HTTP commun expose toujours le seul statut HTTP, sans le champ `code` du corps Problem Details (RFC 7807).
Méthode : lire la fonction de traduction d'erreur et lancer son test (`./outils/test front/socle/http`).

## Le fait

Le client HTTP commun transforme une réponse d'erreur en exception qui ne porte que le statut HTTP ; le `code` métier du corps (ex. `CLIENT_DEJA_ARCHIVE`) est perdu.

```text
lever ErreurHttp(reponse.statut)     // l.118 — le corps Problem Details n'est pas lu
```

## Scénario et conséquence

Un écran qui doit distinguer deux 409 (déjà archivé, non archivé) relit lui-même le corps de la réponse. Les modules clients, catalogue et facturation le font chacun à leur façon ; un changement du format d'erreur côté back cassera certains écrans et pas d'autres, sans qu'aucun test ne le signale.

## Arbitrage

1 — Le client lit le corps Problem Details et expose `code` sur l'erreur — Pour : une seule lecture, tous les modules en profitent · Contre : touche le socle partagé, à coordonner entre modules · Coût : moyen.
2 — Une fonction utilitaire de lecture du code, appelée par chaque écran — Pour : non intrusif · Contre : la lecture reste dupliquée à chaque appel · Coût : faible.
3 — Ne rien faire — Pour : aucun risque immédiat · Contre : la divergence entre modules s'accroît · Coût : croissant.

**Retenu (proposition)** : option 1 — le sujet est commun à toute l'application, la correction se décide une fois.

## Mise en œuvre

- Fichiers : `front/socle/http/client-http`, ses tests ; puis les écrans qui relisent le corps (à inventorier à l'étape 0).
- Écarté, ne pas y revenir : fonction utilitaire par écran (duplication maintenue).
- Invariant à préserver : une erreur sans corps Problem Details garde son comportement actuel.
- Ne pas toucher : le format d'erreur côté back.
- Tests : erreur avec corps → `code` exposé (rouge avant correction) ; sans corps → statut seul ; corps invalide → pas d'exception secondaire.
- Ce qui invaliderait ce choix : une décision écrite plaçant la lecture des erreurs dans chaque module.

## Recherche de doublons (au moment de la création)

- Recherche : étiquette `issu-de-revue` + « client HTTP » + `client-http`
- Résultat : PROJ-97 porte sur le même client mais pour la pagination → **périmètre différent** → ticket PROJ-140 créé ; PROJ-97 et PROJ-140 se référencent mutuellement (traitement groupé possible).
````

---

## 5. Adapter à votre contexte

- **Pas d'outil de ticketing** : le brouillon devient une entrée du rapport persisté (`docs/reviews/` ou `docs/audits/`), avec une colonne de statut ; la recherche de doublons se fait dans ces fichiers.
- **Outil de ticketing sans étiquettes** : utilisez un préfixe de titre (`[issu-de-revue]`) ou un champ dédié, et notez la convention dans le fichier d'instructions du dépôt.
- **Volume élevé en audit** : regroupez par axe × module plutôt que par finding, et gardez la liste des `DIM-n` dans le corps.
- **Contexte régulé** : ajoutez au ticket la version de la doctrine épinglée utilisée par la revue, et le nom du rôle qui a donné le go.

---

## 6. Pour aller plus loin

- [`../09-revue-de-code-assistee.md`](../09-revue-de-code-assistee.md) — § 16 (dette et tickets)
- [`../22-mesure-et-amelioration-continue.md`](../22-mesure-et-amelioration-continue.md) — exploiter les étiquettes confirmé / faux-positif
- [`../13-connecteurs-et-integrations.md`](../13-connecteurs-et-integrations.md) — lecture et écriture dans l'outil de ticketing
- [`modele-rapport-de-review.md`](modele-rapport-de-review.md) — l'annexe « Tickets brouillons »
