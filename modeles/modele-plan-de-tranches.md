# Modèle — Plan de tranches d'une user story

> **À qui s'adresse ce modèle** : à la développeuse, au développeur ou à l'architecte qui prépare l'implémentation d'une user story, seul ou avec l'agent `feature-implement` ; à la personne qui valide le plan avant la première ligne de code.
>
> **Ce que vous saurez après l'avoir lu** : quand rédiger un plan de tranches, quelles rubriques il doit contenir pour que l'agent `implementer` exécute chaque tranche sans rien inventer, et à quoi ressemble un plan rempli sur un cas concret.
>
> **Temps de lecture** : 8 minutes.

## Sommaire

1. [En bref](#1-en-bref)
2. [Quand l'utiliser](#2-quand-lutiliser)
3. [Le gabarit à copier](#3-le-gabarit-à-copier)
4. [Règles de rédaction](#4-règles-de-rédaction)
5. [Exemple rempli](#5-exemple-rempli)
6. [Adapter à votre contexte](#6-adapter-à-votre-contexte)
7. [Pour aller plus loin](#7-pour-aller-plus-loin)

---

## 1. En bref

- Le plan de tranches est le **contrat** entre l'humain qui valide et les agents qui exécutent : périmètre, décisions de conception, tranches, tests rouges attendus, sortie vérifiable de chaque tranche.
- Les **décisions se prennent dans le plan**, pas pendant l'implémentation : un trou de spécification fait s'arrêter l'`implementer` (ou, pire, le fait inventer).
- Chaque tranche se **livre**, se **teste** et se **relit** seule, et tient dans **un commit**.
- Ordre de référence : **contrat d'API → domaine → persistance → front**.
- Le plan est **validé par un humain** avant la première tranche (point de contrôle de `feature-implement`).

## 2. Quand l'utiliser

- **Avant toute implémentation d'une user story**, après le triage (`ticket-triage`, voir [modele-rapport-de-triage.md](modele-rapport-de-triage.md)) et avant de lancer `feature-implement` — qui, de toute façon, présente un plan et attend sa validation : ce modèle en donne la forme.
- **Pour une story à plusieurs couches** (API, domaine, persistance, front) ou à plusieurs critères d'acceptation : c'est là que le découpage évite la dérive.
- **Pour décider d'un découpage en plusieurs PR** quand la story est trop grosse (axe « par taille », voir [12 — Conventions Git et traçabilité](../12-conventions-git-et-tracabilite.md)).

Où le ranger : dans le dossier d'analyse du dépôt, par exemple `docs/analysis/proj-123-plan-<sujet>.md`, pour qu'il soit versionné, relu et cherchable.

Pour un bug simple, le rapport de triage suffit : son plan fait office de tranche unique.

## 3. Le gabarit à copier

```markdown
# PROJ-<n> — <titre de la story> — Plan de tranches

| | |
|---|---|
| **Ticket** | PROJ-<n> — <titre> |
| **Analyse / spec** | <lien vers la spec, l'ADR, le rapport de triage> |
| **Branche** | `feat/PROJ-<n>-<description>` — base `main` <sha court> |
| **Rédigé le** | AAAA-MM-JJ, par <rôle> (avec / sans agent) |
| **Validé par** | <rôle> le AAAA-MM-JJ |
| **Statut** | brouillon / validé / en cours / terminé |

## 1. Périmètre

Ce que la story livre, en 3 à 5 phrases. Une seule intention (sinon : proposer un découpage
en branches et PR distinctes avant d'aller plus loin).

**Hors périmètre** : <ce qui n'est pas livré ici, et où cela sera traité>.

## 2. Critères d'acceptation → tranches

| CA | Énoncé (résumé) | Tranche(s) | Test rouge pilote prévu |
|---|---|---|---|
| CA-<n>-01 | | T | |

## 3. Décisions de conception (tranchées AVANT d'implémenter)

### DEC-1 — Contrat d'API
Méthode, route, corps de requête, réponse, codes HTTP (et ceux qui n'existent PAS),
format d'erreur, autorisation.

### DEC-2 — …

## 4. Tranches

### T1 · <nom> — couche : <contrat | domaine | persistance | front>
- **Objectif** :
- **Tests rouges attendus** (un cycle chacun, dans l'ordre) :
  1. `<Méthode>_<Condition>_<Résultat>` — CA-<n>-xx
- **Périmètre autorisé** (fichiers ou dossiers) :
- **Décisions applicables** : DEC-1, …
- **Hors périmètre** :
- **Sortie vérifiée** : <commande> → <résultat attendu>

### T2 · …

## 5. Ordre d'exécution et commits

| # | Tranche | Dépend de | Sortie vérifiée | Commit proposé |
|---|---|---|---|---|
| 1 | T1 | — | | `type(scope): description` + `Refs: PROJ-<n>` |

## 6. Points à trancher

| # | Question | Options (pour / contre) | Recommandation | Décidé par / le |
|---|---|---|---|---|

## 7. Défauts existants repérés (non traités ici)

| # | Constat | Traitement proposé |
|---|---|---|

## 8. Définition de « terminé »

- [ ] Chaque CA couvert par un test vu rouge puis vert (ou écart explicitement listé et acté)
- [ ] Chaque tranche relue en deux passes (conformité au plan, puis qualité)
- [ ] Build sans avertissement ; tests unitaires, d'intégration et front verts (preuves citées)
- [ ] Lint et vérification de types propres
- [ ] Un commit par tranche, au format Conventional Commits
- [ ] `self-review` passée
```

## 4. Règles de rédaction

| Règle | Pourquoi |
|---|---|
| **Les décisions se prennent dans le plan, pas pendant l'implémentation.** | L'`implementer` n'invente pas le design : un trou de spécification le fait s'arrêter et remonter. Un plan sans décisions, ce sont des allers-retours garantis. |
| **Écrire ce qui n'existe pas** (« pas de 409 », « pas de migration »). | Sans cela, un agent comble le vide avec ce qui ressemble au code voisin. |
| **Chaque tranche a une sortie vérifiable** (une commande et son résultat attendu). | C'est le critère objectif de « tranche terminée », pour l'agent comme pour l'humain. |
| **Ordre de référence : contrat d'API → domaine → persistance → front.** | Le contrat est la couture back / front. L'ordre de **codage** peut différer si une tranche en dépend, à condition que chacune reste testable seule — à écrire dans le plan. |
| **Isoler les refactors dans leur propre tranche.** | Leur preuve est que les tests existants restent verts ; ils font l'objet d'un commit `refactor` séparé. |
| **Signaler les exceptions au TDD** (code généré, configuration). | Elles se valident par un humain au moment du plan, pas en cours de route (P2). |
| **Lister les points à trancher avec options, pour / contre et recommandation.** | L'humain doit pouvoir choisir sans relire autre chose (P2). |
| **Périmètre autorisé explicite.** | L'`implementer` s'arrête s'il doit en sortir ; les relecteurs vérifient « ni plus, ni moins ». |
| **Ne citer ni données personnelles ni secrets.** | Le plan est versionné. |

## 5. Exemple rempli

Cas fictif : **Exemplia**, produit **Atlas**, story **PROJ-123**. Extrait : seules quelques tranches sont détaillées.

```markdown
# PROJ-123 — Modifier les coordonnées d'un client — Plan de tranches

| | |
|---|---|
| **Ticket** | PROJ-123 — Modifier les coordonnées d'un client (épopée PROJ-100) |
| **Analyse / spec** | docs/specs/functional/clients-modification.md (12 CA) ; rapport de triage validé |
| **Branche** | `feat/PROJ-123-modification-client` — base `main` a1b2c3d |
| **Rédigé le** | 2026-11-16, par la développeuse avec `feature-implement` |
| **Validé par** | l'architecte le 2026-11-17 |
| **Statut** | validé |

## 1. Périmètre

Livrer la modification d'un client depuis sa fiche : formulaire pré-rempli, tous champs
éditables, confirmation avant enregistrement, historisation du delta, retour à la fiche.

**Hors périmètre** : modification depuis la liste de recherche (PROJ-124), suppression
(PROJ-127), verrouillage optimiste (sujet transverse, ADR à venir).

## 2. Critères d'acceptation → tranches

| CA | Énoncé (résumé) | Tranche(s) | Test rouge pilote prévu |
|---|---|---|---|
| CA-123-02 | Badge Actif/Inactif réactif | T7 | composant « décocher Actif bascule le badge » |
| CA-123-03 | Client inconnu → 404 | T2, T4 | `HandleAsync_WhenCustomerNotFound_ReturnsNotFoundWithoutSaving` |
| CA-123-04 | Confirmation → enregistrement → delta historisé | T2, T3, T7 | `HandleAsync_WithValidCommand_UpdatesFieldsAndSavesOnce` |
| CA-123-05 | E-mail ou téléphone obligatoire | T1, T4 | `Validate_WithNoContactChannel_ReturnsChannelRequired` |
| CA-123-12 | « Modifier » masqué pour un lecteur | T8 | composant « absent pour un lecteur » |

## 3. Décisions de conception

### DEC-1 — Contrat `PUT /api/customers/{id}`
Requête miroir de la création, remplacement complet, identifiant dans la route jamais dans
le corps. Réponse 200 avec le client. Profil requis : « rédacteur clients ».
Codes : 200, 400, 401, 403, 404 au format Problem Details. **Pas de 409** (aucune
contrainte d'unicité au niveau client).

### DEC-2 — Historisation
Assurée par le mécanisme transverse existant : aucun code d'historisation à écrire.

### DEC-3 — Persistance
Aucune migration de schéma : aucune colonne ajoutée.

### DEC-4 — Journalisation
Quatre événements (modification demandée, client introuvable, validation refusée,
modification enregistrée), avec identifiant de corrélation, sans donnée personnelle.

## 4. Tranches

### T2 · Handler + journalisation — couche : domaine
- **Objectif** : UpdateCustomerHandler applique la commande à un client chargé en mode
  suivi, puis sauvegarde une seule fois.
- **Tests rouges attendus** :
  1. `HandleAsync_WhenCustomerNotFound_ReturnsNotFoundWithoutSaving` — CA-123-03
  2. `HandleAsync_WithNoContactChannel_ReturnsValidationWithoutSaving` — CA-123-05
  3. `HandleAsync_WithValidCommand_UpdatesFieldsAndSavesOnce` — CA-123-04
  4. `HandleAsync_WithNullCommand_ThrowsArgumentError`
- **Périmètre autorisé** : modules/clients/application/handlers/, modules/clients/
  application/logging/, tests associés.
- **Décisions applicables** : DEC-1, DEC-2, DEC-4.
- **Hors périmètre** : endpoint (T4), front.
- **Sortie vérifiée** : `<tests unitaires> tests/clients/application` → tout vert.

### T5 · Régénération du client d'API — couche : front (code généré)
- **Objectif** : régénérer le client d'API front depuis l'OpenAPI mise à jour en T4.
- **Tests rouges attendus** : aucun — exception « code généré », validée par l'architecte
  le 2026-11-17 ; le code qui consomme le client reste en TDD (T7).
- **Sortie vérifiée** : `<vérification de types du front>` → 0 erreur.

### T6 · Refactor du schéma de formulaire partagé — couche : front
- **Objectif** : le schéma de validation du formulaire de création devient partagé entre
  création et modification ; aucun changement de comportement.
- **Tests rouges attendus** : aucun nouveau — c'est un refactor ; le filet est la suite
  existante de la création.
- **Sortie vérifiée** : tests de la création toujours verts, sans modification.

## 5. Ordre d'exécution et commits

| # | Tranche | Dépend de | Sortie vérifiée | Commit proposé |
|---|---|---|---|---|
| 1 | T1 commande + validateur | — | tests unitaires verts | `feat(clients): ajoute la commande de modification d'un client` |
| 2 | T2 handler + journal | T1 | tests handler verts | `feat(clients): applique la modification d'un client` |
| 3 | T3 lecture suivie | T2 | intégration base conteneurisée verte | `feat(clients): charge un client en mode suivi pour modification` |
| 4 | T4 endpoint | T3 | intégration endpoint verte | `feat(clients): expose PUT /api/customers/{id}` |
| 5 | T5 client d'API | T4 | types front propres | `build(clients-ui): régénère le client d'API des clients` |
| 6 | T6 refactor schéma | — | tests création verts | `refactor(clients-ui): partage le schéma du formulaire client` |
| 7 | T7 écran de modification | T5, T6 | tests de composants verts | `feat(clients-ui): ajoute l'écran de modification d'un client` |
| 8 | T8 bouton sur la fiche | T7 | tests de composants verts | `feat(clients-ui): affiche « Modifier » sur la fiche client` |

Chaque commit porte le footer `Refs: PROJ-123`.

## 6. Points à trancher

| # | Question | Options (pour / contre) | Recommandation | Décidé par / le |
|---|---|---|---|---|
| 1 | CA-123-06 : enregistrer sans changement | A. confirmation systématique (lettre du CA ; modifie le patron commun des formulaires) · B. message informatif sans confirmation (patron conservé ; écart à la lettre du CA) | B | la PO, le 2026-11-18 : B |

## 7. Défauts existants repérés (non traités ici)

| # | Constat | Traitement proposé |
|---|---|---|
| 1 | La recherche du catalogue applique un filtre vide sans garde | Ticket PROJ-131 proposé |
```

## 6. Adapter à votre contexte

- **Taille de la story** : pour deux ou trois tranches, le plan peut vivre dans la description de PR ; au-delà, versionnez-le dans le dépôt.
- **Rédaction par un agent** : `feature-implement` peut produire le brouillon du plan à partir du rapport de triage ; il reste un **brouillon étiqueté** jusqu'à validation humaine (P13).
- **Identifiants de décisions** : `DEC-n` est une suggestion ; si votre équipe numérote ses ADR, une décision structurante du plan devient un ADR (`docs/adr/`) et le plan y renvoie.
- **Convention de nommage des tests** : adaptez le format `Méthode_Condition_Résultat` à votre langage (phrases descriptives dans certains écosystèmes).
- **Stack sans front ou sans base** : supprimez les couches inutiles, gardez l'ordre « contrat d'abord ».

## 7. Pour aller plus loin

- [10 — TDD et implémentation par tranches](../10-tdd-et-implementation-par-tranches.md) — tranches verticales, brief de l'`implementer`, deux passes de relecture, traçabilité.
- [12 — Conventions Git et traçabilité](../12-conventions-git-et-tracabilite.md) — un commit par tranche, découpage en PR.
- [Modèle de rapport de triage](modele-rapport-de-triage.md) · [Modèle de description de PR](modele-description-pr.md) · [Modèle d'ADR](modele-adr.md).
