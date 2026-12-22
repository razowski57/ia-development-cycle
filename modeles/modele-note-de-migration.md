# Modèle — Note de migration

> **À qui s'adresse ce modèle** : au développeur et à l'architecte qui préparent une montée de version, un remplacement de composant, un changement d'architecture ou une migration de données, à l'agent `spec-writer` qui en rédige le brouillon, et à l'exploitant qui la relit avant la mise en production.
> **Ce que vous saurez après l'avoir lu** : quand écrire une note de migration, les cinq règles qui la rendent fiable, le gabarit complet à copier, et un exemple rempli sur le produit fictif Atlas.
> **Temps de lecture** : 15 minutes.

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

Une **note de migration** dit tout ce qu'il faut pour passer d'un état à un autre **sans casse** : contexte, analyse d'impact **couche par couche**, risques, changements de code avant / après, plan d'exécution avec **point de non-retour**, **retour arrière**, critères de validation et surveillance.

Sa qualité se mesure au **sujet non loupé** : une couche oubliée (une variable d'environnement, un rapport qui lit l'ancienne colonne) fait échouer une migration aussi sûrement qu'une erreur de code. C'est pourquoi chaque couche reçoit un verdict explicite, même « Non impacté — justification ».

La note décrit ; les humains et l'outil de déploiement GitOps exécutent. Aucun agent ne lance de commande sur un environnement partagé (P1, G3).

## 2. Quand l'utiliser

| Type | Exemples génériques |
|---|---|
| Montée de version | Version majeure du framework back, du framework front, de l'ORM, de l'environnement d'exécution |
| Remplacement de composant | Changer de fournisseur d'identité, de moteur de base de données, de bibliothèque d'interface |
| Changement d'architecture | Extraire un service, passer d'appels synchrones à de la messagerie asynchrone |
| Migration de données | Changement de schéma, de format, de règle de calcul ou de numérotation appliquée à l'existant |

Pas besoin de note pour une montée de version corrective sans rupture annoncée, ni pour une migration de schéma purement additive (nouvelle colonne optionnelle) : la description de PR suffit.

Emplacement : `docs/migrations/AAAA-MM-JJ-PROJ-<n>-<sujet>.md`. La procédure opérateur détaillée, si elle est nécessaire, va dans `docs/runbooks/` et la note y renvoie.

## 3. Règles

1. **Exhaustivité** : chaque couche est inspectée — back, front, plateforme (images, manifests de déploiement, CI), configuration et secrets, données.
2. **Pas de raccourci** : une couche non touchée s'écrit « **Non impacté — {justification}** ». Une section vide ou absente est un défaut.
3. **Avant / après** pour chaque changement de code, numéroté (`B-n` back, `F-n` front, `P-n` plateforme, `D-n` données) et relié à l'analyse d'impact. Un changement retiré garde son numéro : « B-3 — retiré (raison) ».
4. **Retour arrière toujours documenté**, même « impossible » — et dans ce cas, ce qui protège à la place.
5. **Vérifiable** : chaque étape et chaque critère de validation se contrôlent par une commande ou une observation.

Et quatre règles propres au travail avec l'IA :

6. **Recherche dans la documentation officielle** de la version cible (notes de version, ruptures de compatibilité, guide de migration), avec lien et date. Jamais de mémoire (P11).
7. **Aucune valeur de secret** : on nomme la clé, jamais sa valeur.
8. **Aucun chiffre figé** sur l'état de production : une **case à remplir** au moment de l'exécution, ou la requête qui le mesure avec sa date.
9. **Repousser l'irréversible** : quand c'est possible, l'étape sans retour (suppression d'une colonne, d'une séquence, d'un ancien service) part dans une livraison ultérieure, après une période d'observation.

## 4. Le gabarit à copier

````markdown
# Note de migration — {Titre}

## Informations

| Champ | Valeur |
|---|---|
| **Date** | {AAAA-MM-JJ} |
| **Rédaction** | {proposé par IA / rôle}, validé par {rôles} le {date} |
| **Statut** | {Brouillon — proposé par IA · Validée · Exécutée le … · Annulée} |
| **Type** | {Montée de version · Remplacement de composant · Changement d'architecture · Migration de données} |
| **Source** | {version ou composant actuel} |
| **Cible** | {version ou composant cible} |
| **Criticité** | {Faible · Moyenne · Haute · Critique} |
| **Estimation** | {S · M · L · XL} |
| **Modules impactés** | {…} |
| **Ticket** | PROJ-{n} |
| **Vérifié contre** | `{branche}` `{SHA}` |
| **Runbook** | {docs/runbooks/… ou « non nécessaire »} |

## Contexte

### Situation actuelle
### Motivation
{Fin de support, vulnérabilité (CVE), performance, conformité, besoin métier.}
### Cible
### Références
- {Notes de version / guide de migration officiel — lien + date de consultation}
- {ADR, spec, tickets}

## Analyse d'impact

### Back
| # | Fichier ou motif de recherche | Impact | Description |
|---|---|---|---|
| B-1 | {…} | {🔴 majeur / 🟡 mineur} | {…} |
{Dépendances, code, configuration, enregistrement des services, persistance, tests, build.}
{Ou : Non impacté — justification}

### Front
| # | Fichier ou motif | Impact | Description |
|---|---|---|---|
| F-1 | {…} | {…} | {…} |
{Dépendances, code, outillage, tests. Ou : Non impacté — justification}

### Plateforme
{Images, manifests de déploiement, CI, orchestrateur de conteneurs, observabilité.
Ou : Non impacté — justification}

### Configuration et secrets
| Clé | Avant | Après | Action |
|---|---|---|---|
| {nom de la clé, jamais la valeur d'un secret} | {…} | {…} | {Ajouter · Modifier · Supprimer} |

### Données
| # | Objet | Changement | Données existantes |
|---|---|---|---|
| D-1 | {table, colonne, index} | {…} | {transformation, nettoyage, volume mesuré par …} |

## Risques

| # | Risque | Probabilité | Impact | Mitigation |
|---|---|---|---|---|
| R-1 | {…} | {Faible · Moyenne · Haute} | {…} | {…} |

## Changements de code

### B-1 — {Description}

**Fichiers impactés** : {liste ou motif}

**Avant** :
```text
{code actuel}
```

**Après** :
```text
{code cible}
```

**Justification** : {…}

## Plan d'exécution

### Prérequis bloquants hors équipe
- [ ] {accès, validation, créneau, sauvegarde — fournis par une autre équipe}

### Étapes
| # | Étape | Prérequis | Qui | Contrôle |
|---|---|---|---|---|
| 1 | {…} | Prérequis bloquants | {rôle} | {commande ou observation} |

### Notes de déploiement
- {Différences entre le poste local et les environnements}
- {Ordre de déploiement : migration avant application, back avant front…}
- {Véhicule : PR sur le dépôt de déploiement, appliquée par l'outil GitOps}

### Point de non-retour
{À quelle étape le retour arrière n'est plus possible, et pourquoi.}

## Retour arrière

### Procédure
1. {…}

### Prérequis
### Données après retour arrière

## Critères de validation

### Après migration
- [ ] {contrôle} — valeur observée : ______ (heure : ______)

### Surveillance
- [ ] {métrique, seuil, durée d'observation}

## Points ouverts

| # | Question | À qui | Bloquant ? |
|---|---|---|---|

## Journal

| Date | Changement |
|---|---|
````

## 5. Exemple rempli

> Exemple fictif : entreprise Exemplia, produit Atlas, module facturation. La migration met en œuvre l'ADR-0007 ([modele-adr.md](modele-adr.md)) et introduit le composant décrit dans [modele-spec-technique.md](modele-spec-technique.md). Le code est en pseudo-code.

````markdown
# Note de migration — Séries de numérotation par type de document

## Informations

| Champ | Valeur |
|---|---|
| **Date** | 2026-11-18 |
| **Rédaction** | proposé par IA (`spec-writer`, skill `migration-note`), validé par l'architecte et l'exploitant le 2026-11-21 |
| **Statut** | Validée |
| **Type** | Migration de données + remplacement de mécanisme |
| **Source** | Séquence native `invoice_number_seq`, numéro attribué à la création du brouillon |
| **Cible** | Table `numbering_series` + composant `document-numbering`, numéro attribué à la validation |
| **Criticité** | Haute (documents légaux) |
| **Estimation** | M |
| **Modules impactés** | facturation (back, front), document-numbering |
| **Ticket** | PROJ-131 (prérequis de PROJ-123) |
| **Vérifié contre** | `main` `c3d4e5f` |
| **Runbook** | non nécessaire : migration appliquée par le job de migration au déploiement |

## Contexte

### Situation actuelle
Le numéro de facture vient de la séquence native `invoice_number_seq`, consommée à la création du
brouillon. Tout brouillon abandonné ou tout échec d'écriture laisse un trou.

### Motivation
Conformité : numérotation continue et sans trou exigée pour les documents légaux. Prérequis des
avoirs (PROJ-123), qui ont besoin de leur propre série.

### Cible
Numéro attribué à la validation par `document-numbering` ; séries `INV-<année>` et `CN-<année>`.

### Références
- ADR-0007 ; spec docs/specs/technical/document-numbering.md
- Documentation officielle du moteur de base de données : séquences et verrous de ligne (consultée le 2026-11-17)

## Analyse d'impact

### Back
| # | Fichier ou motif de recherche | Impact | Description |
|---|---|---|---|
| B-1 | `ValidateInvoice` | 🔴 majeur | Attribuer le numéro à la validation, via `document-numbering` |
| B-2 | `CreateInvoiceDraft` | 🔴 majeur | Ne plus attribuer de numéro au brouillon |
| B-3 | — | — | Retiré : la lecture du numéro dans l'export comptable était supposée lire la séquence ; vérifié, elle lit la colonne `number` (export `accounting_export:57`) |
| B-4 | recherche `invoice_number_seq` dans tout le dépôt | 🟡 mineur | 2 tests d'intégration utilisent la séquence pour préparer des données ; remplacés par le double en mémoire |

### Front
| # | Fichier ou motif | Impact | Description |
|---|---|---|---|
| F-1 | `InvoiceHeader` | 🟡 mineur | Un brouillon affiche « Brouillon » au lieu d'un numéro |
| F-2 | `InvoiceListFilters` | 🟡 mineur | Le filtre par numéro exclut les brouillons (numéro absent) |

### Plateforme
- Images, manifests de l'application, CI : **Non impacté** — aucune nouvelle dépendance ni nouveau
  service ; la migration de schéma passe par le job de migration existant.
- P-1 Observabilité : nouvelle alerte sur la latence de validation (99e centile > 200 ms pendant
  10 minutes), à ajouter dans la configuration d'alerting du module.

### Configuration et secrets
| Clé | Avant | Après | Action |
|---|---|---|---|
| `Billing__Numbering__LockTimeout` | — | `00:00:05` | Ajouter (valeur par défaut, identique sur tous les environnements) |
| Secrets | — | — | Non impacté — aucune nouvelle connexion ni nouveau compte |

### Données
| # | Objet | Changement | Données existantes |
|---|---|---|---|
| D-1 | `numbering_series` | Création de la table (série, année, préfixe, dernier numéro, statut) | — |
| D-2 | `numbering_series` | Initialisation : `INV-2026` au plus grand numéro de facture **validée** de 2026 ; `CN-2026` à 0 | Valeur mesurée au déploiement par la requête de pré-vol (case à remplir) |
| D-3 | `invoices.number` | Mise à `null` du numéro des **brouillons** ; sauvegarde préalable dans `draft_numbers_backup` | Nombre de brouillons numérotés : case à remplir au déploiement |
| D-4 | `invoice_number_seq` | **Conservée** dans cette livraison ; suppression dans PROJ-132 après 30 jours d'observation | — |

## Risques

| # | Risque | Probabilité | Impact | Mitigation |
|---|---|---|---|---|
| R-1 | Compteur `INV-2026` initialisé trop bas → doublon de numéro | Faible | Critique | Pré-vol ; contrainte d'unicité sur `number` (une erreur plutôt qu'un doublon) ; contrôle après migration |
| R-2 | Contention sur la série lors de la facturation mensuelle | Faible | Moyen | Mesuré à 45 ms au 99e centile (ADR-0007) ; alerte P-1 ; déploiement hors fin de mois |
| R-3 | Validation en cours pendant la bascule | Moyenne | Faible | La validation est transactionnelle ; au pire, échec visible et validation à refaire |
| R-4 | Un consommateur externe lit le numéro des brouillons | Faible | Moyen | Recherche dans les contrats publiés : aucun usage (Q-1 pour confirmation) |

## Changements de code

### B-1 — Attribuer le numéro à la validation

**Fichiers impactés** : `ValidateInvoice`

**Avant** :
```text
// le brouillon porte déjà un numéro
invoice.status = Validated
invoices.save(invoice)
```

**Après** :
```text
transaction = database.begin()
result = numbering.allocate(SeriesKey(Invoice, invoice.year), transaction)
if result.isError: transaction.rollback(); return result.error
invoice.number = result.value.formatted
invoice.status = Validated
invoices.save(invoice, transaction)
transaction.commit()
```

**Justification** : l'attribution et l'écriture sont validées ou annulées ensemble : aucun trou (ADR-0007).

### B-2 — Brouillon sans numéro

**Fichiers impactés** : `CreateInvoiceDraft`

**Avant** :
```text
invoice.number = format(nextval("invoice_number_seq"))
```

**Après** :
```text
invoice.number = none
```

**Justification** : un brouillon abandonné ne doit plus consommer de numéro.

### F-1 — Affichage d'un brouillon

**Fichiers impactés** : `InvoiceHeader`

**Avant** :
```text
title = invoice.number
```

**Après** :
```text
title = invoice.number ?? "Brouillon"
```

**Justification** : le numéro est désormais absent avant validation.

## Plan d'exécution

### Prérequis bloquants hors équipe
- [ ] Le référent conformité confirme que les trous **historiques** ne sont pas à corriger (Q-2).
- [ ] L'exploitant confirme la sauvegarde de la base de production de la veille.
- [ ] Créneau de déploiement hors des trois derniers et des deux premiers jours ouvrés du mois.

### Étapes
| # | Étape | Prérequis | Qui | Contrôle |
|---|---|---|---|---|
| 1 | Merge de la PR n° 43 (D-1 à D-3, B-1, B-2, B-4, F-1, F-2, P-1) | Revue validée, CI verte | Développeuse | Pipeline vert sur `main` |
| 2 | Pré-vol en recette puis en production (requête `preflight_numbering.sql`, lecture seule) | Étape 1 | Exploitant | Plus grand numéro validé 2026 : ______ ; brouillons numérotés : ______ |
| 3 | PR sur le dépôt de déploiement (nouvelle version), appliquée par l'outil GitOps ; le job de migration s'exécute avant l'application | Étape 2 | Développeuse (PR), exploitant (validation) | Job de migration terminé avec succès |
| 4 | Contrôles après migration (voir Critères) | Étape 3 | Exploitant + développeuse | Cases ci-dessous remplies |
| 5 | Ouverture de la période d'observation de 30 jours ; ticket PROJ-132 planifié | Étape 4 | Lead technique | Ticket PROJ-132 créé |

### Notes de déploiement
- Poste local : la base est recréée par les migrations ; aucune action particulière.
- Recette et production : identiques ; la migration de données s'exécute dans le job de migration,
  **avant** le démarrage de la nouvelle version de l'API.
- Aucun agent n'exécute de commande sur un environnement ; le pré-vol est lancé par l'exploitant.

### Point de non-retour
**Aucun dans cette livraison.** La séquence native est conservée (D-4) et les numéros retirés des
brouillons sont sauvegardés (D-3). Le point de non-retour sera la suppression de la séquence dans
PROJ-132.

## Retour arrière

### Procédure
1. PR de retour à la version précédente sur le dépôt de déploiement, appliquée par l'outil GitOps.
2. L'exploitant resynchronise la séquence native au plus grand numéro attribué
   (`resync_invoice_sequence.sql`) — **obligatoire**, sinon la prochaine facture prendrait un numéro
   déjà attribué par le nouveau mécanisme.
3. Facultatif : restaurer les numéros des brouillons depuis `draft_numbers_backup`.

### Prérequis
Table `draft_numbers_backup` présente ; script de resynchronisation relu et testé en recette.

### Données après retour arrière
Les factures validées par le nouveau mécanisme gardent leur numéro ; la continuité est assurée par
l'étape 2. Les avoirs éventuellement émis restent valides mais ne peuvent plus être créés.

## Critères de validation

### Après migration
- [ ] `INV-2026.last` = plus grand numéro validé relevé au pré-vol — observé : ______
- [ ] `CN-2026.last` = 0 — observé : ______
- [ ] Brouillons avec numéro : 0 — observé : ______ ; lignes sauvegardées : ______
- [ ] Première facture validée après déploiement = numéro relevé + 1 — observé : ______ (heure : ______)
- [ ] Requête de détection des doublons de numéro : 0 ligne — observé : ______

### Surveillance
- [ ] Latence de validation : 99e centile < 200 ms (alerte P-1), pendant 30 jours.
- [ ] Erreurs `LockTimeout` : 0 par jour.
- [ ] Requête de détection des trous sur les séries 2026, quotidienne pendant 30 jours : 0 nouveau trou.

## Points ouverts

| # | Question | À qui | Bloquant ? |
|---|---|---|---|
| Q-1 | Un partenaire lit-il le numéro des brouillons via un export non documenté ? | PO | Non (aucun usage trouvé dans les contrats publiés) |
| Q-2 | Les trous historiques de 2026 doivent-ils être justifiés auprès du service comptable ? | Référent conformité | Oui |

## Journal

| Date | Changement |
|---|---|
| 2026-11-18 | Création, brouillon `spec-writer` |
| 2026-11-20 | Revue : B-3 retiré après vérification de l'export comptable ; ajout de la sauvegarde D-3 (demande de l'exploitant) |
| 2026-11-21 | Validée par l'architecte et l'exploitant |
````

**Ce que montre l'exemple :**

- Chaque couche a un **verdict**, y compris « Non impacté — justification » pour la plateforme et les secrets.
- **B-3 retiré** garde son numéro et sa raison : personne ne croira à un oubli.
- Les volumes de production sont des **cases à remplir** au moment de l'exécution, pas des chiffres figés.
- **L'irréversible est repoussé** : la séquence est conservée, les données retirées sont sauvegardées ; la livraison n'a pas de point de non-retour.
- Le retour arrière contient l'étape **piège** (resynchroniser la séquence), celle qu'on oublie sous pression.
- Le déploiement passe par une **PR sur le dépôt de déploiement**, appliquée par l'outil GitOps : aucun agent ne touche l'environnement (G3).

## 6. Adapter à votre contexte

- **Couches** : adaptez la liste de l'analyse d'impact à votre architecture (applications mobiles, traitements par lots, entrepôt de données…). Gardez la règle : chaque couche a un verdict.
- **Criticité** : définissez ce qui rend une migration « Haute » ou « Critique » (données légales, données personnelles, indisponibilité) et qui doit alors valider (exploitant, sécurité, conformité).
- **Runbook séparé** : au-delà de cinq étapes manuelles ou d'une fenêtre d'intervention, sortez la procédure dans `docs/runbooks/` et gardez dans la note le quoi et le pourquoi.
- **Période d'observation** : fixez une durée par défaut avant toute étape irréversible (30 jours dans l'exemple).
- **Mode dégradé** : si votre outillage ne permet pas de rendre ou de tester la migration localement, l'agent prépare la note, liste les étapes manuelles et le déclare (P15).

## 7. Pour aller plus loin

- [../11-documentation-produite-avec-l-ia.md](../11-documentation-produite-avec-l-ia.md) — section 10, notes de migration et runbooks
- [modele-adr.md](modele-adr.md) — la décision mise en œuvre par cette migration
- [modele-spec-technique.md](modele-spec-technique.md) — le composant introduit
- [../04-catalogue-des-agents.md](../04-catalogue-des-agents.md) — `spec-writer` et `ops-change`
- [../05-catalogue-des-skills.md](../05-catalogue-des-skills.md) — `migration-note`, `data-migrations`, `gitops`
- [../14-securite-confidentialite-et-conformite.md](../14-securite-confidentialite-et-conformite.md) — secrets et données de production
- [../12-conventions-git-et-tracabilite.md](../12-conventions-git-et-tracabilite.md) — relier note, PR et tickets
- [README.md](README.md) — tous les modèles
