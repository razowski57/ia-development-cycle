# Modèle — Bloc de finding auto-portant

> **À qui s'adresse ce document** : à quiconque écrit, relit ou complète un finding de revue : architecte, développeur, développeuse, ou worker IA.
> **Ce que vous saurez après l'avoir lu** : les champs obligatoires d'un finding, quand utiliser la version complète ou la version courte, et comment écrire un finding qu'on comprend sans ouvrir le code.
> **Temps de lecture** : 10 minutes.

## Sommaire

1. [Quand l'utiliser](#1-quand-lutiliser)
2. [Règles à respecter](#2-règles-à-respecter)
3. [Gabarit — version complète](#3-gabarit--version-complète)
4. [Gabarit — version courte](#4-gabarit--version-courte)
5. [Gabarit — variantes](#5-gabarit--variantes)
6. [Exemples remplis](#6-exemples-remplis)
7. [Adapter à votre contexte](#7-adapter-à-votre-contexte)
8. [Pour aller plus loin](#8-pour-aller-plus-loin)

**En bref** : un finding dit le fait, montre l'extrait, raconte le scénario et sa conséquence, prouve son origine, et, dès qu'il est majeur, porte un contrat de mise en œuvre avec les options écartées comme barrières.

---

## 1. Quand l'utiliser

| Situation | Version |
|---|---|
| 🔴 bloquant ou 🟠 majeur, ou plusieurs conceptions plausibles | **complète** (options, retenu, mise en œuvre) |
| 🟡 mineur ou ⚪ suggestion à correction évidente | **courte** (ligne `Correction :`) |
| Constat non confirmé | ajouter la variante **à vérifier** |
| Dimension intégration | ajouter la variante **couture** (deux côtés) |
| Divergence avec une spec | ajouter l'option **Amender la spec** |
| Défaut qui pèse plus lourd sur un autre axe | ajouter le champ **Route vers** |

---

## 2. Règles à respecter

- **Identifiant** `DIM-n` : `DIM` ∈ `BACK`, `FRONT`, `TEST`, `SEC`, `ARCH`, `INT`, `PLAT` ; `n` compteur du rapport du worker, toutes sévérités confondues. La sévérité n'est **jamais** dans l'identifiant. En passe 2 et suivantes : `P2-DIM-n`.
- **Titre** : en langage naturel, sans jargon, avec **pastille + mot** de sévérité et l'**origine**.
- **Ancrage normalisé** : chemin depuis la racine, séparateurs `/`, `:ligne`. Un ancrage principal, puis les autres sites. Sans ancrage naturel : le dire et nommer les deux côtés.
- **Origine prouvée** (diff, `git blame`, diff de rendu) ; **stack de correction** distincte de la dimension.
- **Auto-portant** : le fait, l'extrait minimal, le scénario, la conséquence. Le lecteur ne doit pas avoir à ouvrir le fichier.
- **Contrat de mise en œuvre obligatoire dès majeur**, avec les **options écartées** (barrières) et des **Pour / Contre entiers**, y compris pour l'option retenue. « Ne rien faire » listée si elle est défendable.
- **Doute** : statut `à vérifier`, méthode de confirmation et ce qui manque.
- **Pas de principe comme argument** : « viole la responsabilité unique » ne vaut que suivi du scénario qui fait mal.
- **Convergence** : un seul bloc, qui cite les identifiants convergents et la sévérité retenue avec son axe.

---

## 3. Gabarit — version complète

````markdown
### <🔴|🟠> <DIM-n> — <titre en langage naturel> (<bloquant|majeur> · <périmètre|préexistant|externe>)

**Où** `<chemin/depuis/la/racine>:<ligne>` (+ `<autre/site>:<ligne>`) · **Axe** <item du plancher, ou « plafond »>
**Origine** `<périmètre|préexistant|externe>` (preuve : <diff / git blame / diff de rendu>) · **Stack** `<front|back|plateforme|transverse>`
<!-- Facultatif : **Convergence** <DIM-m> (même ancrage) — sévérité retenue et axe qui la porte. -->
<!-- Facultatif : **Route vers** <dimension> : <sévérité estimée>. -->

**Le fait.** <Une phrase vérifiable, sans jugement.>

**Extrait.**
```<langage ou text>
<les quelques lignes incriminées, numéros de ligne en commentaire si utile>
```

**Pourquoi ça compte.** <Scénario concret : séquence, données, conditions. Puis la chaîne de conséquence : ce qui arrive à quelqu'un.>

**Options**
  1 — <nom>
      Ce que ça change : <…>
      Pour : <…>   Contre : <…>   Coût : <…>
  2 — <nom>
      Ce que ça change : <…>
      Pour : <…>   Contre : <…>   Coût : <…>
  3 — Ne rien faire, dette écrite
      Pour : <…>   Contre : <…>   Coût : <…>
<!-- Divergence code ↔ spec : ajouter « Amender la spec » avec ses Pour / Contre. -->

**Retenu** — option <N> : <la phrase qui tranche contre les autres>.

**Mise en œuvre**
  - Fichiers : <…>
  - Écarté, ne pas y revenir : <option> (<raison>) · <option> (<raison>)
  - Invariant à préserver : <…>
  - Ne pas toucher : <…>
  - Tests : <tests attendus, dont celui qui échoue avant la correction>
  - Ce qui invaliderait ce choix : <…>
````

> En **post résumé** de PR, la partie « Mise en œuvre » n'apparaît pas : elle voyage dans le **post de lot** ([`modele-post-de-lot.md`](modele-post-de-lot.md)). Elle reste dans le bloc pour un audit persisté sans outil de ticketing, et part dans le corps du ticket pour la dette.

---

## 4. Gabarit — version courte

````markdown
### <🟡|⚪> <DIM-n> — <titre en langage naturel> (<mineur|suggestion> · <origine>)

**Où** `<chemin>:<ligne>` · **Axe** <item du plancher>
**Origine** `<origine>` (preuve : <…>) · **Stack** `<stack>`

**Le fait.** <…>
**Extrait.** `<une ou deux lignes>`
**Pourquoi ça compte.** <une phrase de conséquence>
**Correction :** <la correction évidente, en une ligne, avec un modèle existant à suivre si possible>
````

---

## 5. Gabarit — variantes

Variante **à vérifier** (à ajouter au bloc complet ou court) :

````markdown
**Statut** `à vérifier` — <ce qui n'a pas pu être constaté>.
**Méthode de confirmation** : <commande, écran à lancer, donnée à consulter>.
**Ce qui manque** : <accès, environnement, capture, information métier>.
````

Variante **couture** (dimension intégration ; les **deux côtés** sont obligatoires) :

````markdown
**Où** côté A `<chemin>:<ligne>` · côté B `<chemin>:<ligne>` · **Axe** <contrat HTTP | messages | identité | migrations | configuration>

**Extrait — côté A (<back|producteur>).**
```<langage ou text>
<…>
```
**Extrait — côté B (<front|consommateur>).**
```<langage ou text>
<…>
```
**Ce qui casse, et dans quel scénario.** <…>
````

Option **Amender la spec** (divergence code ↔ spec) :

````markdown
  <N> — Amender la spec `<chemin de la spec>` (§ <section>)
      Ce que ça change : l'écrit décrit le comportement actuel du code.
      Pour : <l'écrit redit la vérité, la dette documentaire se ferme>
      Contre : <entérine un changement peut-être jamais arbitré>   Décideur : <PO | architecte>
````

---

## 6. Exemples remplis

> **Exemples fictifs** (Exemplia, produit Atlas, module clients, PR n° 42). Pseudo-code ; les chemins omettent l'extension.

### 6.1 Version complète — bloquant avec convergence

````markdown
### 🔴 BACK-1 — La réactivation répond « succès » mais le client reste archivé (bloquant · périmètre)

**Où** `back/clients/application/ReactiverClientHandler:75` (+ `back/clients/domaine/Client:212`) · **Axe** plafond (cohérence de l'état de l'entité)
**Origine** `périmètre` (preuve : les deux méthodes sont ajoutées par le diff `main...a1b2c3d`) · **Stack** `back`
**Convergence** : ARCH-2 (même ancrage, axe « où vit la règle ») — sévérité retenue : celle de BACK-1, mieux étayée (scénario reproductible à chaque appel).

**Le fait.** `effacerArchivage()` vide le motif et la date d'effet, mais pas la date d'archivage ni son auteur. Le traitement décide lui-même que le client est archivé en lisant le motif.

**Extrait.**
```text
// ReactiverClientHandler.traiter
si client.motifArchivage est vide :              // l.71
    retourner Erreur.ClientNonArchive(id)
client.effacerArchivage()                         // l.75

// Client.effacerArchivage                        // l.212
motifArchivage = vide
dateEffetArchivage = vide
```

**Pourquoi ça compte.** Un client archivé le 2 mars est réactivé : l'API répond 200. Sa date d'archivage reste renseignée : il reste dans la liste des archivés, et un nouvel archivage est refusé (409 `CLIENT_DEJA_ARCHIVE`). La fonctionnalité ne fonctionne dans aucun cas.

**Options**
  1 — Méthode d'entité `tenterReactivation`, symétrique de `tenterArchivage`
      Ce que ça change : l'entité vide ses quatre champs et refuse un client actif.
      Pour : un seul domicile pour la règle, testable sans base.   Contre : touche l'entité.   Coût : faible.
  2 — Compléter `effacerArchivage`, garder le test d'état dans le traitement
      Pour : diff minimal.   Contre : la règle reste hors de l'entité, contraire à l'ADR 0007.   Coût : très faible.
  3 — Ne rien faire
      Pour : aucun.   Contre : fonctionnalité inopérante livrée.   Coût : incident en recette.

**Retenu** — option 1 : la règle d'état appartient à l'entité (`docs/adr/0007-regles-d-etat-dans-les-entites.md`).

**Mise en œuvre**
  - Fichiers : `back/clients/domaine/Client`, `back/clients/application/ReactiverClientHandler`, tests de l'entité, du traitement et d'intégration.
  - Écarté, ne pas y revenir : option 2 (règle sans domicile) · mise à jour directe en base (contourne l'entité et l'historisation).
  - Invariant à préserver : un client actif n'a aucun des quatre champs d'archivage renseigné.
  - Ne pas toucher : `tenterArchivage`, le schéma de base.
  - Tests : `tenterReactivation` sur archivé vide les 4 champs (rouge avant correction) ; sur actif rend faux ; traitement → 409 `CLIENT_NON_ARCHIVE` ; intégration : réactiver puis archiver à nouveau réussit.
  - Ce qui invaliderait ce choix : une spec qui demande de conserver l'historique du dernier archivage.
````

### 6.2 Version complète — majeur sécurité

````markdown
### 🟠 SEC-1 — La route de réactivation n'a pas de règle d'autorisation (majeur · périmètre)

**Où** `back/clients/api/RoutesClients:188` · **Axe** autorisation — décision explicite par route
**Origine** `périmètre` (preuve : route ajoutée par le diff `main...a1b2c3d`) · **Stack** `back`

**Le fait.** La route `POST /clients/{id}/reactivation` est déclarée sans règle d'autorisation ; la route voisine d'archivage en déclare une.

**Extrait.**
```text
groupe.post("/{id}/reactivation", reactiver)            // l.188
groupe.post("/{id}/archivage", archiver)
      .exiger(regle: "gestion-clients")                  // l.176, route voisine
```

**Pourquoi ça compte.** Le bouton « Réactiver » est masqué aux personnes sans le rôle de gestion, mais tout utilisateur authentifié peut appeler la route directement et réactiver n'importe quel client. Exploitabilité : compte interne requis, pas d'exposition anonyme → majeur, pas bloquant.

**Options**
  1 — Appliquer la même règle que l'archivage
      Pour : symétrie, une règle pour les deux gestes.   Contre : à changer si la réactivation doit être plus restreinte.   Coût : une ligne + un test.
  2 — Créer une règle dédiée à la réactivation
      Pour : granularité fine.   Contre : nouveau rôle dans le fournisseur d'identité, non demandé par le ticket.   Coût : moyen.
  3 — Ne rien faire
      Pour : aucun.   Contre : faille d'autorisation livrée.   Coût : élevé.

**Retenu** — option 1 : le ticket ne distingue pas les deux gestes ; la symétrie est la règle la plus sûre.

**Mise en œuvre**
  - Fichiers : `back/clients/api/RoutesClients`, tests d'intégration de l'API clients.
  - Écarté, ne pas y revenir : règle dédiée (rôle non demandé) · contrôle dans le traitement (l'autorisation se décide à l'entrée de l'API).
  - Invariant à préserver : chaque route du groupe déclare explicitement sa règle.
  - Ne pas toucher : la configuration du fournisseur d'identité, les autres routes.
  - Tests : appel sans le rôle → 403 (rouge avant correction) ; avec le rôle → 200.
  - Ce qui invaliderait ce choix : une règle métier réservant la réactivation à un autre rôle.
````

### 6.3 Variante couture — majeur intégration

````markdown
### 🟠 INT-1 — La date d'effet n'a pas le même format des deux côtés (majeur · périmètre)

**Où** côté A `docs/specs/technical/openapi.yaml:812` · côté B `front/modules/clients/appels/reactivation-client:34` · **Axe** contrat HTTP — sérialisation des dates
**Origine** `périmètre` (preuve : la fonction d'appel est ajoutée par le diff) · **Stack** `front`

**Extrait — côté A (contrat).**
```text
dateEffet:
  type: string
  format: date        # « 2026-03-10 »
```
**Extrait — côté B (front).**
```text
corps = { dateEffet: dateSaisie.versTexteIso() }   // l.34 → « 2026-03-10T00:00:00.000Z »
```
**Ce qui casse, et dans quel scénario.** Dès que l'utilisatrice saisit une date d'effet, l'API refuse la demande (400). Sans date, la réactivation passe : le défaut ne se voit pas en test manuel rapide.

**Retenu** — formater la date en `AAAA-MM-JJ` à partir du type généré depuis le contrat. Détail du contrat de mise en œuvre : lot L3.
````

### 6.4 Version courte avec variante à vérifier

````markdown
### 🟠 FRONT-2 — L'erreur de la modale est dessinée à côté du composant de champ (majeur · périmètre)

**Où** `front/modules/clients/ecrans/ModaleReactivation:52` · **Axe** états d'interface — divergence et parité de rendu
**Origine** `périmètre` (composant ajouté par le diff) · **Stack** `front`

**Le fait.** En cas d'erreur, la modale affiche un paragraphe posé sous le formulaire, alors que le composant de champ du design system expose un emplacement de message d'erreur.
**Extrait.** `si erreur : afficher Paragraphe(style: "erreur", texte: erreur.message)   // l.52`
**Pourquoi ça compte.** Divergence : toute évolution du composant de champ laissera cette copie en arrière. Parité : hors du composant, le message peut perdre son espacement et son association au champ pour les lecteurs d'écran.

**Statut** `à vérifier` (parité de rendu uniquement ; la divergence est confirmée par l'interface du composant).
**Méthode de confirmation** : lancer l'application, provoquer un 409, comparer avec la modale d'archivage.
**Ce qui manque** : un rendu constaté (écran lancé ou capture).

**Correction :** passer le message au composant de champ par son emplacement d'erreur (contrat détaillé dans le lot L3).
````

### 6.5 Version courte — mineur

````markdown
### 🟡 FRONT-4 — Le bouton reste actif pendant l'envoi (mineur · périmètre)

**Où** `front/modules/clients/ecrans/ModaleReactivation:61` · **Axe** formulaires — état de soumission
**Origine** `périmètre` (composant ajouté par le diff) · **Stack** `front`

**Le fait.** Le bouton « Confirmer » n'est pas désactivé pendant la requête.
**Extrait.** `Bouton(auClic: soumettre, libelle: t("clients.reactivation.confirmer"))`
**Pourquoi ça compte.** Un double clic envoie deux requêtes ; la seconde reçoit un 409 et affiche une erreur après un succès.
**Correction :** désactiver le bouton pendant l'envoi, comme dans la modale d'archivage.
````

---

## 7. Adapter à votre contexte

- **Longueur** : si vos findings majeurs dépassent régulièrement une page, vos options sont trop détaillées ; gardez une ligne par Pour, Contre et coût.
- **Extraits sensibles** : si le code contient des données de test réalistes ou des secrets (ce qui est déjà un finding), masquez-les dans l'extrait.
- **Langue du code** : l'extrait reste dans la langue réelle du code ; le reste du finding dans la langue de l'équipe.
- **Contexte régulé** : ajoutez une ligne « Référence d'exigence » (contrôle de sécurité, exigence réglementaire) aux findings de sécurité.

---

## 8. Pour aller plus loin

- [`../09-revue-de-code-assistee.md`](../09-revue-de-code-assistee.md) — § 11 (format d'un finding) et § 12 (sévérité)
- [`modele-rapport-de-review.md`](modele-rapport-de-review.md) — où les blocs s'insèrent
- [`modele-post-de-lot.md`](modele-post-de-lot.md) — où voyage le contrat de mise en œuvre
- [`modele-ticket-issu-de-revue.md`](modele-ticket-issu-de-revue.md) — le finding projeté en ticket
