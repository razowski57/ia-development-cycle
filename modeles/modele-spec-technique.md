# Modèle — Spec technique

> **À qui s'adresse ce modèle** : à l'architecte et au développeur qui demandent à l'agent `spec-writer` de spécifier ou de rétro-spécifier un composant, et à toute personne qui relit la spec avant validation.
> **Ce que vous saurez après l'avoir lu** : quand écrire une spec technique plutôt qu'une spec technico-fonctionnelle, quelles règles la rendent utile, le gabarit complet à copier, un exemple rempli sur le produit fictif Atlas, et le gabarit de la variante technico-fonctionnelle.
> **Temps de lecture** : 15 minutes.

## Sommaire

1. [En bref](#1-en-bref)
2. [Quand l'utiliser](#2-quand-lutiliser)
3. [Règles](#3-règles)
4. [Le gabarit à copier](#4-le-gabarit-à-copier)
5. [Exemple rempli](#5-exemple-rempli)
6. [Variante technico-fonctionnelle](#6-variante-technico-fonctionnelle)
7. [Adapter à votre contexte](#7-adapter-à-votre-contexte)
8. [Pour aller plus loin](#8-pour-aller-plus-loin)

---

## 1. En bref

Une **spec technique** est le **contrat d'un composant réutilisable** : ce qu'il fait et ne fait pas, ses interfaces publiques, ce qu'il garantit, comment le configurer, l'utiliser et le tester. Elle permet à un développeur de **consommer le composant sans lire son code**. Elle documente le **quoi** et le **pourquoi**, jamais le **comment**.

Elle suit douze sections fixes (gabarit `tech-spec-template`), précédées d'un tableau d'informations et d'une synthèse, et suivies des points ouverts et du journal des révisions. Une section sans objet s'écrit « N/A — justification » : elle ne disparaît jamais.

## 2. Quand l'utiliser

| Situation | Gabarit | Skill de démarche |
|---|---|---|
| Créer un composant (bibliothèque, service, SDK, pattern transverse) | **Spec technique** (ce modèle) | `spec-from-idea` |
| Documenter un composant existant | **Spec technique** (ce modèle) | `retro-spec-component` |
| Spécifier une feature métier à partir d'un document métier | Spec technico-fonctionnelle ([§6](#6-variante-technico-fonctionnelle)) | `spec-from-business-doc` |
| Documenter une feature métier existante | Spec technico-fonctionnelle ([§6](#6-variante-technico-fonctionnelle)) | `retro-spec-feature` |

**Repère simple** : si le lecteur principal est un **développeur qui appelle** le code, c'est une spec technique. Si c'est un **PO qui valide un comportement métier**, c'est une spec technico-fonctionnelle.

Emplacement : `docs/specs/technical/<composant>.md` (nom stable, sans version).

## 3. Règles

1. **Interfaces publiques uniquement.** Pas de méthodes internes, pas de corps de méthode : des signatures et des contrats.
2. **Chaque section commence par une phrase qui dit pourquoi elle compte.**
3. **« N/A — justification »** pour une section sans objet. Une section absente ne dit pas si elle a été oubliée ou jugée inutile.
4. **Exemples exécutables**, tirés des consommateurs réels ou des tests en rétro-spec — ou clairement marqués « pseudo-code ».
5. **Décisions argumentées** : chaque choix structurant a une ADR en section 2 (locale) ou un renvoi vers `docs/adr/` (transverse), avec les options écartées.
6. **Affirmations vérifiées** : en rétro-spec, chaque comportement garanti est confirmé par le code ou un test (fichier:ligne). Ce qui n'a pas pu l'être va en **points ouverts** (P11).
7. **Versions vérifiées** dans la documentation officielle (lien et date), jamais de mémoire.
8. **Ancrage** : date, SHA de base, statut, journal des révisions.
9. **Langue** : prose dans la langue de l'équipe ; code et identifiants dans la langue du code.
10. **Brouillon étiqueté** (« Brouillon — proposé par IA ») jusqu'à la validation de l'architecte (P13).
11. **Auto-critique avant présentation** : quels sujets un relecteur exigeant jugerait-il non traités ? (erreurs, concurrence, sécurité, migration, exploitation, périmètre exclu).

## 4. Le gabarit à copier

````markdown
# {Nom du composant}

| | |
|---|---|
| **Version** | {majeur.mineur} |
| **Créé le** | {AAAA-MM-JJ} |
| **Statut** | {Brouillon — proposé par IA · En revue · Validé · Implémenté · Archivé · Remplacé par …} |
| **Vérifié contre** | `{branche}` `{SHA}` ({AAAA-MM-JJ}) |
| **Ticket** | PROJ-{n} |
| **Décisions liées** | {ADR-NNNN, …} |
| **Propriétaire** | {rôle ou équipe} |

## Synthèse

{5 à 10 lignes : ce que fait le composant, qui l'utilise, décisions clés, risques, points ouverts.}

## 1. Objectifs et contexte

{Pourquoi cette section compte.}

### 1.1 Objectif
{Le problème résolu.}

### 1.2 Périmètre
- **Le composant fait** : {…}
- **Le composant ne fait pas** : {…}

### 1.3 Consommateurs cibles
{Modules, couches, équipes.}

## 2. Décisions d'architecture

### ADR-{n} : {Décision affirmative}
- **Contexte** : {…}
- **Décision** : {…}
- **Alternatives écartées** : {chaque option, avec sa raison de rejet}
- **Conséquences** : {positives et négatives}

{Décisions transverses : renvoi vers docs/adr/NNNN-….md}

## 3. Contrats d'interface

### 3.1 Interfaces publiques
```text
{Signature, paramètres, préconditions, retour, erreurs possibles — documentation incluse}
```

### 3.2 Types publics
{Enregistrements, énumérations, objets de transfert.}

### 3.3 Points d'extension et d'enregistrement
{Comment le composant s'enregistre ou s'étend.}

## 4. Comportements garantis

### 4.1 Invariants
### 4.2 Gestion d'erreurs
### 4.3 Concurrence
### 4.4 Performance

## 5. Structure

### 5.1 Organisation du projet
### 5.2 Diagramme
### 5.3 Dépendances

## 6. Configuration

### 6.1 Enregistrement
### 6.2 Options
| Option | Type | Défaut | Validation | Description |
|---|---|---|---|---|

## 7. Guide d'utilisation

### 7.1 Installation
### 7.2 Exemples
### 7.3 Usages recommandés
### 7.4 Usages à proscrire

## 8. Contraintes et limitations

### 8.1 Contraintes techniques
### 8.2 Limitations connues
### 8.3 Dette technique

## 9. Guide de test

### 9.1 Stratégie
### 9.2 Utilitaires de test fournis

## 10. Évolution

### 10.1 Évolutions prévues
### 10.2 Guide de migration

## 11. Intégrations

### 11.1 Composants liés
### 11.2 Événements

## 12. Glossaire (optionnel)

## Points ouverts

| # | Question | Contexte | À qui | Statut |
|---|---|---|---|---|
| Q-1 | {…} | {…} | {rôle} | Ouvert |

## Journal des révisions

| Version | Date | SHA | Changement et raison |
|---|---|---|---|
| {0.1} | {AAAA-MM-JJ} | `{SHA}` | {Création (brouillon IA)} |
````

## 5. Exemple rempli

> Exemple fictif : entreprise Exemplia, produit Atlas. Le composant applique l'ADR-0007 ([modele-adr.md](modele-adr.md)). Les signatures sont en **pseudo-code** pour rester indépendantes du langage ; dans votre dépôt, écrivez-les dans le langage du code.

````markdown
# Composant de numérotation des documents (`document-numbering`)

| | |
|---|---|
| **Version** | 1.1 |
| **Créé le** | 2026-10-14 |
| **Statut** | Implémenté |
| **Vérifié contre** | `main` `e4f5a6b` (2026-11-28) |
| **Ticket** | PROJ-131 |
| **Décisions liées** | ADR-0007 |
| **Propriétaire** | équipe facturation |

## Synthèse

`document-numbering` attribue les numéros légaux des documents d'Atlas (factures, avoirs) :
continus, chronologiques et **sans trou** par série. Le numéro est attribué dans la transaction qui
valide le document, par un compteur en table verrouillé (ADR-0007) ; un retour arrière annule
l'attribution. Consommateurs : module facturation. Risque principal : contention sur une série
très sollicitée (mesuré : 45 ms au 99e centile à 40 validations par minute). Points ouverts :
annulation d'un avoir numéroté (Q-1), dépassement de 9 999 documents par série (Q-2).

## 1. Objectifs et contexte

Cette section fixe ce que le composant promet, et surtout ce qu'il ne promet pas.

### 1.1 Objectif
Garantir une numérotation conforme à la réglementation (continue, sans trou, par série), sans que
chaque module réimplémente la logique de verrouillage.

### 1.2 Périmètre
- **Le composant fait** : ouvrir et clôturer des séries ; attribuer le prochain numéro d'une série
  dans une transaction fournie ; formater le numéro ; exposer le dernier numéro attribué.
- **Le composant ne fait pas** : attribuer un numéro hors transaction ; réserver ou libérer un
  numéro ; décider **quand** un document doit être numéroté (règle métier du consommateur) ;
  numéroter des documents non légaux (identifiants techniques).

### 1.3 Consommateurs cibles
Module facturation (validation de facture, validation d'avoir). Futur : bons de commande (10.1).

## 2. Décisions d'architecture

Décision transverse : **ADR-0007** — compteur en table, verrouillé dans la transaction de validation
(docs/adr/0007-numerotation-des-factures-sans-trou.md).

### ADR-1 : Le composant exige la transaction du consommateur
- **Contexte** : l'absence de trou n'est garantie que si l'incrément et l'écriture du document sont
  validés ou annulés ensemble.
- **Décision** : `allocate` reçoit la transaction en paramètre et échoue sans elle.
- **Alternatives écartées** : ouvrir une transaction interne (l'écriture du document pourrait
  échouer après l'incrément : trou) ; transaction implicite liée au contexte d'exécution (rend
  l'exigence invisible à la lecture de l'appel).
- **Conséquences** : l'appel est un peu plus verbeux ; l'erreur `TransactionRequired` rend
  l'oubli visible dès le premier test.

### ADR-2 : Erreurs métier en type résultat, pas en exception
- **Contexte** : une série clôturée ou inexistante est un cas attendu, que l'appelant doit traiter.
- **Décision** : `allocate` rend un `Result<DocumentNumber, NumberingError>`. Seules les pannes
  d'infrastructure (base indisponible) lèvent une exception.
- **Alternatives écartées** : exceptions pour tout (cas attendus noyés dans la gestion d'erreurs
  techniques).
- **Conséquences** : cohérent avec la convention d'erreurs du module facturation.

## 3. Contrats d'interface

Seuls les membres publics sont décrits ; ils forment le contrat que les consommateurs peuvent utiliser.

### 3.1 Interfaces publiques
```text
interface DocumentNumbering
  /// Attribue le prochain numéro de la série, dans la transaction fournie.
  /// Préconditions : transaction ouverte ; série ouverte.
  /// Retour : le numéro attribué ; il n'existe réellement qu'une fois la transaction validée.
  /// Erreurs : SeriesNotFound, SeriesClosed, TransactionRequired, LockTimeout.
  allocate(series: SeriesKey, transaction: Transaction) -> Result<DocumentNumber, NumberingError>

  /// Lecture seule, hors verrou : dernier numéro validé de la série (supervision, contrôles).
  peekLast(series: SeriesKey) -> Result<DocumentNumber | none, NumberingError>

interface NumberingSeriesAdmin
  /// Ouvre une série. Erreur si elle existe déjà.
  openSeries(type: DocumentType, year: Year, prefix: Text, startAt: Integer = 1) -> Result<SeriesKey, NumberingError>
  /// Clôture une série : plus aucune attribution possible.
  closeSeries(series: SeriesKey) -> Result<Nothing, NumberingError>
```

### 3.2 Types publics
| Type | Nature | Contenu |
|---|---|---|
| `SeriesKey` | objet-valeur | `documentType`, `year` |
| `DocumentNumber` | objet-valeur | `series`, `sequence` (entier ≥ 1), `formatted` (texte, ex. `CN-2026-0042`) |
| `DocumentType` | énumération | `Invoice`, `CreditNote` |
| `NumberingError` | énumération | `SeriesNotFound`, `SeriesClosed`, `SeriesAlreadyExists`, `TransactionRequired`, `LockTimeout` |

### 3.3 Points d'extension et d'enregistrement
Un nouveau type de document = une valeur de `DocumentType` + une série ouverte par migration de
données. Aucun autre point d'extension.

## 4. Comportements garantis

Ces garanties sont celles que les tests protègent ; un consommateur peut s'y fier.

### 4.1 Invariants
- Pour une série, les numéros des transactions validées forment la suite 1, 2, 3… sans trou ni doublon.
- `formatted` est unique sur toutes les séries (contrainte d'unicité en base).
- Un numéro n'est jamais réattribué, même si le document est ensuite annulé.

### 4.2 Gestion d'erreurs
Erreurs métier en `Result` (ADR-2). `LockTimeout` après le délai `lockTimeout` : la transaction
de l'appelant doit être annulée et peut être rejouée en entier.

### 4.3 Concurrence
Attributions sérialisées **par série** (verrou de ligne) ; séries différentes indépendantes.
`peekLast` ne prend pas de verrou et peut rendre une valeur déjà dépassée.

### 4.4 Performance
Une lecture verrouillée et une mise à jour par attribution. Mesure (recette, 2026-10-10, test de
charge `numbering-load`) : 12 ms en médiane, 45 ms au 99e centile à 40 validations par minute sur une
même série.

## 5. Structure

L'organisation aide à savoir où chercher ; elle ne décrit pas l'implémentation.

### 5.1 Organisation du projet
```text
src/shared/document-numbering/
├── contract/        interfaces et types publics (section 3)
├── persistence/     table numbering_series, verrou de ligne
└── registration/    enregistrement du composant
```

### 5.2 Diagramme
```mermaid
flowchart LR
    VAL(["Validation d'un avoir<br/>module facturation"]):::actor
    TX["Transaction<br/>du consommateur"]:::tech
    NUM["document-numbering<br/>allocate"]:::core
    SER[("numbering_series<br/>ligne verrouillée")]:::store
    DOC[("credit_notes")]:::store
    OK{"Validation de<br/>la transaction ?"}:::decision

    VAL -->|"ouvre"| TX
    TX -->|"passe la transaction"| NUM
    NUM -->|"verrouille et incrémente"| SER
    TX -->|"écrit l'avoir numéroté"| DOC
    TX --> OK
    OK -.->|"échec : tout est annulé, aucun trou"| SER

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```
**Légende** : jaune = consommateur · bleu = composant · violet = mécanisme technique · vert, cylindre = tables · rouge, losange = issue de la transaction · pointillé = retour arrière.

### 5.3 Dépendances
La base de données du module facturation (verrou de ligne) ; aucune autre dépendance.

## 6. Configuration

### 6.1 Enregistrement
Enregistré une fois au démarrage du service facturation, via le module `registration`.

### 6.2 Options
| Option | Type | Défaut | Validation | Description |
|---|---|---|---|---|
| `lockTimeout` | durée | 5 s | > 0 et ≤ 30 s, vérifiée au démarrage | Attente maximale du verrou de série |
| `format` | texte | `{prefix}-{year}-{sequence:0000}` | doit contenir `{sequence}` | Format de `formatted` |

## 7. Guide d'utilisation

### 7.1 Installation
Référencer le module `document-numbering` depuis le module consommateur ; aucune migration à
écrire côté consommateur (la table est gérée par le composant).

### 7.2 Exemples
```text
// Pseudo-code — validation d'un avoir
transaction = database.begin()
result = numbering.allocate(SeriesKey(CreditNote, 2026), transaction)
if result.isError:
    transaction.rollback()
    return result.error            // ex. SeriesClosed → message à l'utilisateur
creditNote.number = result.value.formatted
creditNotes.save(creditNote, transaction)
transaction.commit()               // le numéro n'existe qu'à partir d'ici
```

### 7.3 Usages recommandés
- Attribuer le numéro **le plus tard possible** dans la transaction de validation, après les
  contrôles métier : le verrou est tenu moins longtemps.
- En cas de `LockTimeout`, rejouer **toute** la transaction.

### 7.4 Usages à proscrire
- Attribuer un numéro à un brouillon.
- Mettre en cache un numéro, ou en calculer un à partir de `peekLast() + 1`.
- Appeler `allocate` dans une transaction séparée de l'écriture du document.

## 8. Contraintes et limitations

### 8.1 Contraintes techniques
Base de données avec verrou de ligne et niveau d'isolation au moins « lecture validée ».

### 8.2 Limitations connues
- Le format par défaut prévoit quatre chiffres : au-delà de 9 999 documents par série et par an,
  le comportement n'est pas spécifié (Q-2).
- Pas de répartition sur plusieurs bases.

### 8.3 Dette technique
Aucune connue à cette version.

## 9. Guide de test

### 9.1 Stratégie
- Tests unitaires du formatage et des erreurs.
- Tests d'intégration sur une vraie base : 200 attributions concurrentes → suite sans trou
  (`numbering_is_gapless_under_concurrency`) ; échec forcé après incrément → compteur inchangé.

### 9.2 Utilitaires de test fournis
Un double en mémoire, `InMemoryDocumentNumbering`, qui respecte les invariants 4.1 (pour les tests
unitaires des consommateurs). Il ne simule pas la concurrence.

## 10. Évolution

### 10.1 Évolutions prévues
Série pour les bons de commande (2027, non planifiée).

### 10.2 Guide de migration
Passage depuis la séquence native : voir la note
docs/migrations/2026-11-18-PROJ-131-series-de-numerotation.md.

## 11. Intégrations

### 11.1 Composants liés
Module facturation (seul consommateur).

### 11.2 Événements
N/A — le composant n'émet ni ne consomme d'événement. L'événement de validation de facture est émis
par le module facturation, après validation de la transaction.

## 12. Glossaire
- **Série** : suite de numéros pour un type de document et une année.
- **Trou** : numéro absent entre deux numéros attribués d'une même série.

## Points ouverts

| # | Question | Contexte | À qui | Statut |
|---|---|---|---|---|
| Q-1 | Un avoir numéroté peut-il être annulé, et par quel document ? | Un numéro n'est jamais libéré (4.1) | PO + référent conformité | Ouvert |
| Q-2 | Comportement au-delà de 9 999 documents par série ? | Volume actuel : environ 6 000 factures par an | architecte | Ouvert |

## Journal des révisions

| Version | Date | SHA | Changement et raison |
|---|---|---|---|
| 0.1 | 2026-10-14 | `a1b2c3d` | Création, brouillon `spec-writer` (cas : idée de composant) |
| 1.0 | 2026-10-20 | `b2c3d4e` | Validée par l'architecte ; ajout de l'ADR-1 après revue |
| 1.1 | 2026-11-28 | `e4f5a6b` | Réalignée sur le code livré (PR n° 44) : `peekLast` sans verrou (4.3) ; statut Implémenté |
````

**Ce que montre l'exemple :**

- La **synthèse** permet de décider en trente secondes si la suite vous concerne.
- Le **périmètre** dit ce que le composant ne fait pas : la règle « quand numéroter » reste au consommateur.
- La performance est **mesurée**, avec la référence du test de charge.
- La section 11.2 est **« N/A — justification »**, pas supprimée.
- Le journal montre le **réalignement après livraison** : la spec décrit le code livré, au SHA indiqué.

## 6. Variante technico-fonctionnelle

Pour une **feature métier**, utilisez le gabarit `functional-spec-template` ci-dessous. Il est lu par le PO (sections 1, 3, 5, 9, 12) et par le développeur (tout). Emplacement : `docs/specs/functional/<module>-<feature>.md`.

````markdown
# {Nom de la feature}

{Même tableau d'informations et même synthèse que la spec technique.}

## 1. Contexte et périmètre
### 1.1 Objectif métier
### 1.2 Périmètre fonctionnel (inclus / exclu)
### 1.3 Acteurs
### 1.4 Document source (référence, version)

## 2. Modèle de domaine
### 2.1 Entités
| Entité | Type (racine d'agrégat / entité / objet-valeur) | Description |
|---|---|---|
### 2.2 Relations (diagramme de données)
### 2.3 Identifiants typés
### 2.4 Invariants de domaine

## 3. Règles métier
### RG-001 : {Nom}
- **Description** : {…}
- **Condition** : `SI {condition} ALORS {action} SINON {erreur}`
- **Cas limites** : {…}
- **Source** : {exigence ou fichier:ligne}

## 4. Vue implémentation
### 4.1 Écritures (commandes)
| Opération | Description | Règles appliquées |
|---|---|---|
### 4.2 Lectures (requêtes)
### 4.3 Validateurs

## 5. Parcours utilisateur
### 5.1 Chemin nominal
### 5.2 Cas d'erreur
| Étape | Erreur | Code | Message utilisateur |
|---|---|---|---|
### 5.3 Cas alternatifs

## 6. Contrats d'API
### 6.1 Endpoints
| Méthode | Route | Opération | Succès | Erreurs |
|---|---|---|---|---|
### 6.2 Exemples de requêtes et de réponses

## 7. Schéma de données
### 7.1 Tables
### 7.2 Migrations
### 7.3 Données de référence

## 8. Intégrations
### 8.1 Appels externes (contrat, délai, nouvelle tentative)
### 8.2 Événements
| Événement | Émetteur | Abonnés | Contenu |
|---|---|---|---|
### 8.3 Notifications

## 9. Matrice de cas
| # | Scénario | Entrée | Sortie attendue | Règle |
|---|---|---|---|---|

## 10. Scénarios de test
### 10.1 Unitaires (au moins un par règle)
### 10.2 Intégration (dérivés des parcours)
### 10.3 Critères d'acceptation

## 11. Traçabilité
| Exigence source | Règle | Opération | Endpoint | Test |
|---|---|---|---|---|

## 12. Questions ouvertes et hypothèses
| # | Question | Contexte | Impact | Statut |
|---|---|---|---|---|
| # | Hypothèse | Justification |
|---|---|---|

## Journal des révisions
````

Extrait rempli (Atlas, avoirs partiels) :

```markdown
### RG-003 : Pas d'avoir au-delà du facturé
- **Description** : la quantité créditée cumulée d'une ligne ne dépasse jamais la quantité facturée.
- **Condition** : `SI quantité_déjà_créditée + quantité_demandée > quantité_facturée
  ALORS refuser (CREDIT_EXCEEDS_INVOICED) SINON accepter`
- **Cas limites** : seuls les avoirs **validés** comptent ; un brouillon ne réserve rien.
- **Source** : PROJ-123, CA-3

| # | Scénario | Entrée | Sortie attendue | Règle |
|---|---|---|---|---|
| 3 | Avoir au-delà du reste | ligne de 5 unités, 4 créditées, demande de 2 | 422, `CREDIT_EXCEEDS_INVOICED`, « 1 unité au plus… » | RG-003 |
```

## 7. Adapter à votre contexte

- **Sections** : les douze sections sont un plancher. Un composant très simple peut avoir beaucoup de « N/A — justification » ; ne supprimez pas les titres.
- **Langage des signatures** : écrivez-les dans le langage du composant ; gardez le pseudo-code pour les specs écrites avant tout code.
- **Rédaction des contrats d'API** : si votre convention d'erreurs suit Problem Details (RFC 7807), montrez-le dans les exemples de la section 6 de la variante technico-fonctionnelle.
- **Validation** : décidez qui valide une spec technique (architecte seul, ou architecte + référent du module consommateur) et écrivez-le dans le fichier d'instructions du dépôt.
- **Synchronisation avec le code** : imposez la mise à jour de la spec dans la PR qui change le contrat (case du gabarit de PR, G5).

## 8. Pour aller plus loin

- [../11-documentation-produite-avec-l-ia.md](../11-documentation-produite-avec-l-ia.md) — sections 4 à 6 (cas d'entrée et structures) et 8 (versionner un document)
- [modele-adr.md](modele-adr.md) — l'ADR-0007 appliquée par ce composant
- [modele-note-de-migration.md](modele-note-de-migration.md) — la migration qui a introduit le composant
- [modele-user-story.md](modele-user-story.md) — les stories que la variante technico-fonctionnelle trace
- [../04-catalogue-des-agents.md](../04-catalogue-des-agents.md) — l'agent `spec-writer`
- [../05-catalogue-des-skills.md](../05-catalogue-des-skills.md) — `tech-spec-template`, `functional-spec-template`, `spec-from-idea`, `retro-spec-component`
- [../02-lexique.md](../02-lexique.md) — objet-valeur, racine d'agrégat, CQRS, type résultat
- [README.md](README.md) — tous les modèles
