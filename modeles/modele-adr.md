# Modèle — ADR (fiche de décision d'architecture)

> **À qui s'adresse ce modèle** : à l'architecte et au lead technique qui consignent une décision, au développeur qui demande à l'agent `spec-writer` d'en rédiger le brouillon, et à toute personne (ou tout agent de revue) qui doit comprendre plus tard pourquoi le code est ainsi.
> **Ce que vous saurez après l'avoir lu** : quand écrire une ADR, quelles règles suivre pour qu'elle reste utile dans deux ans, le gabarit à copier et un exemple complet sur le produit fictif Atlas.
> **Temps de lecture** : 10 minutes.

## Sommaire

1. [En bref](#1-en-bref)
2. [Quand l'utiliser](#2-quand-lutiliser)
3. [Règles](#3-règles)
4. [Le gabarit à copier](#4-le-gabarit-à-copier)
5. [Exemple rempli](#5-exemple-rempli)
6. [Adapter à votre contexte](#6-adapter-à-votre-contexte)
7. [Pour aller plus loin](#7-pour-aller-plus-loin)

---

## 1. En bref

Une **ADR** (*Architecture Decision Record*) répond à quatre questions : **quel problème**, **quelles options**, **quel choix**, **quelles conséquences**. Elle tient souvent en une page. Sa partie la plus précieuse est la liste des **options écartées avec leur raison de rejet** : c'est elle qui évite de rouvrir le débat, et qui empêche un agent de revue de signaler comme défaut un choix délibéré (P12).

L'agent rédige le brouillon ; l'architecte décide ; l'ADR est discutée et acceptée par PR (P1, P13). Une ADR acceptée ne se réécrit pas : elle est remplacée par une nouvelle.

## 2. Quand l'utiliser

Écrivez une ADR quand la décision :

- [ ] est **coûteuse à défaire** (schéma de données, format d'échange, choix de bibliothèque structurante, découpage en services) ;
- [ ] **touche plusieurs modules ou équipes** ;
- [ ] **va surprendre** un nouvel arrivant (« pourquoi ne pas avoir fait simplement X ? ») ;
- [ ] **déroge** à une convention, une checklist ou une ADR existante ;
- [ ] répond à une **contrainte externe** (légale, contractuelle, sécurité) qu'on ne devine pas en lisant le code.

N'en écrivez pas pour un choix évident, réversible et conforme aux conventions (P2) : un commentaire de PR suffit.

**Où la ranger** : une décision **transverse** va dans `docs/adr/NNNN-<titre>.md` ; une décision **locale** à un composant va dans la section 2 de sa spec technique (voir [modele-spec-technique.md](modele-spec-technique.md)), avec le même contenu.

## 3. Règles

| Règle | Pourquoi |
|---|---|
| **Titre affirmatif** : la décision, pas la question (« Numéroter les factures par compteur verrouillé en base ») | Le titre seul, dans une liste, doit informer |
| **Au moins deux options réellement envisagées**, dont l'option « ne rien changer » quand elle est crédible | Une ADR à une seule option est une justification après coup |
| **Une raison de rejet par option écartée**, et ce qu'il faudrait pour la reconsidérer | C'est la mémoire du raisonnement |
| **Faits mesurés plutôt qu'opinions** dans le contexte, avec la source (commande, document officiel, lien et date) | P11 |
| **Conséquences négatives écrites** | Une décision sans inconvénient n'a pas été examinée |
| **Une section Vérification** : comment on s'assure que la décision est respectée (test, règle d'analyse statique, item de checklist de revue) | Une règle non outillée dérive (G5) |
| **Rôles, pas de noms** pour les décideurs | Le document reste lisible quand l'équipe change |
| **Immuable une fois acceptée** : changement = nouvelle ADR ; l'ancienne passe à « Remplacée par ADR-NNNN » | L'historique du raisonnement reste lisible |
| **Correction factuelle = encart daté** (« Correction du AAAA-MM-JJ »), jamais une modification silencieuse | Transparence |
| **Numéro jamais réutilisé**, même pour une ADR rejetée | Les références dans le code et les commits restent valides |
| **Brouillon IA étiqueté** jusqu'à l'acceptation | P13 |

**Statuts** : Proposée · Acceptée · Rejetée · Remplacée par ADR-NNNN · Dépréciée (plus applicable, sans remplaçante).

## 4. Le gabarit à copier

```markdown
# ADR-{NNNN} — {Décision formulée de façon affirmative}

| | |
|---|---|
| **Statut** | {Proposée · Acceptée · Rejetée · Remplacée par ADR-NNNN · Dépréciée} |
| **Date** | {AAAA-MM-JJ de la décision} |
| **Décideurs** | {rôles : architecte, lead technique, PO…} |
| **Consultés** | {rôles ou équipes consultés} |
| **Ticket** | {PROJ-n} |
| **Rédaction** | {proposé par IA / rôle}, validé par {rôle} le {AAAA-MM-JJ} |
| **Liens** | {note de brainstorm, spec, PR de discussion, ADR liées} |

## Contexte

{Pourquoi la question se pose maintenant. Contraintes (légales, techniques, d'exploitation).
Faits mesurés avec leur source (commande + date, documentation officielle + lien + date).
Ce qui est hors sujet.}

## Critères de décision

1. {Critère le plus important}
2. {…}
3. {…}

## Options envisagées

### Option A — {nom}

- **Description** : {en deux ou trois phrases}
- **Pour** : {…}
- **Contre** : {…}

### Option B — {nom}

- **Description** : {…}
- **Pour** : {…}
- **Contre** : {…}

### Option C — {nom}

- {…}

## Décision

{Option retenue, en une ou deux phrases. Ce qui est explicitement décidé, et ce qui ne l'est pas.}

## Options écartées

| Option | Raison du rejet | Ce qu'il faudrait pour la reconsidérer |
|---|---|---|
| {B} | {…} | {…} |
| {C} | {…} | {…} |

## Conséquences

- **Positives** : {…}
- **Négatives** : {…}
- **Désormais, on fait** : {…}
- **Désormais, on ne fait plus** : {…}

## Vérification

- {Test automatisé qui protège la décision — nom ou emplacement}
- {Règle d'analyse statique, gate de CI, ou item de checklist de revue}

## Points ouverts

| # | Question | À qui | Échéance |
|---|---|---|---|
| Q-1 | {…} | {rôle} | {date ou jalon} |

## Journal

| Date | Changement |
|---|---|
| {AAAA-MM-JJ} | {Création (Proposée)} |
```

## 5. Exemple rempli

> Exemple fictif : entreprise Exemplia, produit Atlas, module facturation. Il fait suite à la note de brainstorm sur les avoirs partiels ([modele-note-brainstorm.md](modele-note-brainstorm.md)) et est détaillé par la spec technique du composant de numérotation ([modele-spec-technique.md](modele-spec-technique.md)).

```markdown
# ADR-0007 — Numéroter factures et avoirs par compteur verrouillé en base, attribué à la validation

| | |
|---|---|
| **Statut** | Acceptée |
| **Date** | 2026-10-12 |
| **Décideurs** | architecte, lead technique du module facturation |
| **Consultés** | PO facturation, exploitant de la base de données, référent conformité |
| **Ticket** | PROJ-123 (avoirs partiels), PROJ-131 (migration des compteurs) |
| **Rédaction** | proposé par IA (`spec-writer`), validé par l'architecte le 2026-10-12 |
| **Liens** | docs/analysis/PROJ-123-avoirs-partiels.md · note de brainstorm « Avoir partiel » · PR n° 38 (discussion) · docs/specs/technical/document-numbering.md |

## Contexte

Atlas émet des factures et va émettre des avoirs (PROJ-123). La réglementation applicable impose une
numérotation **continue, chronologique et sans trou** par série. Aujourd'hui, le numéro de facture
vient d'une séquence native de la base, consommée à la création du brouillon.

Faits constatés au commit `a1b2c3d` (2026-10-08) :
- une séquence native n'est pas annulée par le retour arrière d'une transaction : chaque brouillon
  abandonné ou chaque échec d'enregistrement laisse un trou (documentation officielle du moteur de base
  de données, section « séquences », consultée le 2026-10-08) ;
- sur la base de recette, 14 trous sur 2 300 factures de 2026 (requête `numbering_gaps.sql`,
  exécutée le 2026-10-08) ;
- le volume de production est d'environ 300 factures par jour ouvré, avec un pic à 40 par minute lors de
  la facturation mensuelle (métrique `invoices_validated_total`, octobre 2026).

Hors sujet : le format d'affichage du numéro (préfixe, année), déjà fixé par la spec fonctionnelle.

## Critères de décision

1. Aucun trou, y compris en cas d'erreur ou de concurrence.
2. Une série distincte pour les avoirs, sans retoucher la logique à chaque nouveau type de document.
3. Tenir le pic de 40 validations par minute.
4. Pas de nouveau composant à exploiter.

## Options envisagées

### Option A — Séquence native, consommée à la validation

- **Description** : garder la séquence de la base, mais n'attribuer le numéro qu'à la validation.
- **Pour** : changement minimal ; aucune contention.
- **Contre** : un échec après consommation de la séquence (contrôle métier, erreur d'écriture) laisse
  toujours un trou ; le critère 1 n'est pas tenu.

### Option B — Compteur en table, verrouillé dans la transaction de validation

- **Description** : une table `numbering_series` (une ligne par série et par année) ; la validation
  verrouille la ligne, incrémente, écrit le document et valide la transaction en une fois.
- **Pour** : le retour arrière annule aussi l'incrément : aucun trou ; nouvelle série = nouvelle ligne.
- **Contre** : les validations d'une même série sont sérialisées ; il faut migrer le compteur existant.

### Option C — Numérotation différée par un traitement asynchrone

- **Description** : les documents sont validés sans numéro ; un traitement unique attribue les numéros
  dans l'ordre, toutes les minutes, via la messagerie.
- **Pour** : aucune contention à la validation.
- **Contre** : un document validé sans numéro ne peut pas être envoyé au client ; un traitement de plus
  à exploiter et à superviser ; l'ordre chronologique dépend de l'horloge du traitement.

## Décision

Option B. Le numéro est attribué **à la validation**, jamais à la création du brouillon, par un
compteur en table verrouillé dans la même transaction que l'écriture du document. Une série par type de
document et par année (`INV-2026`, `CN-2026`).

Ce qui n'est pas décidé ici : le format d'affichage (spec fonctionnelle) et la stratégie de migration
des compteurs existants (note de migration PROJ-131).

## Options écartées

| Option | Raison du rejet | Ce qu'il faudrait pour la reconsidérer |
|---|---|---|
| A — séquence native à la validation | Ne garantit pas l'absence de trou en cas d'échec après consommation | Une évolution réglementaire qui tolère les trous justifiés |
| C — numérotation asynchrone | Document validé non envoyable ; un composant de plus à exploiter | Un pic durable au-delà de 10 validations par seconde sur une même série |

## Conséquences

- **Positives** : critère légal tenu par construction ; une nouvelle série (bons de commande, plus tard)
  ne demande qu'une ligne de données.
- **Négatives** : les validations d'une même série sont sérialisées. Mesure sur la base de recette :
  validation à 12 ms en médiane, 45 ms au 99e centile sous 40 validations par minute (test de charge du
  2026-10-10). Marge confortable, à surveiller.
- **Désormais, on fait** : toute attribution de numéro passe par le composant `document-numbering`.
- **Désormais, on ne fait plus** : créer une séquence native pour numéroter un document légal ;
  attribuer un numéro à un brouillon.

## Vérification

- Test d'intégration concurrent : 200 validations parallèles sur une même série → numéros 1 à 200,
  sans trou ni doublon (`numbering_is_gapless_under_concurrency`).
- Test d'intégration : échec forcé après incrément → le compteur n'a pas bougé.
- Item de la checklist d'architecture du dépôt : « Un numéro de document légal est-il attribué
  ailleurs que par `document-numbering` ? »
- Alerte d'exploitation si le 99e centile de la validation dépasse 200 ms pendant 10 minutes.

## Points ouverts

| # | Question | À qui | Échéance |
|---|---|---|---|
| Q-1 | Un avoir annulé avant envoi garde-t-il son numéro (avoir d'annulation) ou le libère-t-il ? | PO + référent conformité | Avant la mise en production de PROJ-123 |

## Journal

| Date | Changement |
|---|---|
| 2026-10-09 | Création (Proposée), brouillon `spec-writer` |
| 2026-10-12 | Acceptée après discussion en PR n° 38 ; ajout de la mesure du test de charge |
```

**Ce que montre l'exemple :**

- Le contexte contient des **faits mesurés avec leur source** (requête, métrique, documentation officielle consultée à une date), pas des impressions.
- Chaque option écartée dit **ce qui la rendrait valable** : si le volume change, on sait quoi réexaminer.
- Les conséquences négatives sont **chiffrées** et accompagnées d'une alerte.
- La section Vérification rend la décision **outillée** : un test et un item de checklist la protègent (G5).
- Ce qui n'est pas décidé est écrit, avec un renvoi vers le bon document.

## 6. Adapter à votre contexte

- **Format** : ce gabarit est un enrichissement du format d'ADR le plus courant (contexte, décision, conséquences). Une petite équipe peut se limiter à Contexte, Options, Décision, Conséquences ; gardez toujours les raisons de rejet.
- **Numérotation** : quatre chiffres par dépôt (`0007`) ; préfixez par le module (`FAC-0007`) si plusieurs équipes partagent un dépôt.
- **Processus d'acceptation** : décidez qui accepte (architecte seul, comité, équipe) et écrivez-le dans le fichier d'instructions du dépôt.
- **Décisions de portefeuille** (plusieurs dépôts) : rangez-les dans le dépôt de doctrine ou un dépôt d'architecture, et référencez-les depuis chaque dépôt concerné.
- **Langue** : prose dans la langue de l'équipe, noms techniques dans la langue du code.

## 7. Pour aller plus loin

- [../11-documentation-produite-avec-l-ia.md](../11-documentation-produite-avec-l-ia.md) — section 7, les ADR ; section 2, l'arborescence
- [modele-note-brainstorm.md](modele-note-brainstorm.md) — l'exploration d'options qui précède souvent une ADR
- [modele-spec-technique.md](modele-spec-technique.md) — les décisions locales vivent dans la section 2 d'une spec
- [modele-fichier-instructions-depot.md](modele-fichier-instructions-depot.md) — déclarer `docs/adr/` aux agents (G2)
- [../09-revue-de-code-assistee.md](../09-revue-de-code-assistee.md) — comment les agents de revue respectent les ADR (P12)
- [../01-vision-et-principes.md](../01-vision-et-principes.md) — P1, P2, P12, P13, G5
- [../02-lexique.md](../02-lexique.md) — ADR, option, décision
- [README.md](README.md) — tous les modèles
