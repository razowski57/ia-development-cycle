# Modèle — Note de brainstorm

> **À qui s'adresse ce modèle** : à l'architecte, au PO ou au développeur qui lance l'agent `brainstorm` avant un choix d'évolution, et à toute personne qui relit la note avant sa publication.
> **Ce que vous saurez après l'avoir lu** : quand demander un brainstorm, comment est structurée la note (cadre, trois angles, confrontation, recommandation, options écartées), et à quoi ressemble une note complète sur le produit fictif Atlas.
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

L'agent `brainstorm` ne donne pas **la** réponse : il **structure l'espace des options** et leurs compromis. La note suit toujours le même chemin : cadrer le sujet et les critères d'une bonne solution ; explorer trois angles contrastés (**MVP d'abord**, **risque d'abord**, **coût d'exploitation**) sans aligner leurs conclusions ; confronter les options ; recommander en disant **ce qui ferait changer d'avis** ; documenter les **options écartées et pourquoi** — c'est la moitié de la valeur de la note.

Une note de brainstorm **n'est pas une décision**. L'humain décide (P1, P2) ; la décision est consignée ensuite dans une ADR, une analyse ou une spec, avec un lien vers la note.

## 2. Quand l'utiliser

- **Avant une décision qui engage** : « faut-il… », « quelles options pour… », « pour ou contre… ».
- **Quand plusieurs options sont crédibles** et que les critères tirent dans des sens opposés (vitesse, risque, coût d'exploitation).
- **Avant une spec ou une ADR** : la note validée alimente la section « options envisagées » de l'ADR (voir [modele-adr.md](modele-adr.md)).
- **Pas pour un choix évident, réversible et conforme** aux conventions du dépôt : la règle du doute (P2) réserve les questions aux choix qui le méritent.

## 3. Règles

**Règles de l'agent :**

1. **Les trois angles sont traités successivement et indépendamment.** Chacun peut contredire les autres ; c'est voulu.
2. **Les options écartées restent dans la note**, avec leur raison de rejet et la condition qui les rendrait valables.
3. **Les capacités des technologies se vérifient dans leur documentation officielle** (lien et date), jamais de mémoire (P11).
4. **Le code est lu quand il est pertinent**, et les affirmations sur l'existant citent un fichier.
5. **Publication seulement après validation**, en brouillon marqué « proposé par IA » (P13).

**Conseils de remplissage :**

| Rubrique | Bon réflexe | À éviter |
|---|---|---|
| **Titre** | Une vraie question : « Avoir partiel : par lignes ou par montant libre ? » | Un thème (« Les avoirs ») |
| **Sources lues** | Fichiers, versions, liens et date de consultation | « D'après la doc », sans lien |
| **Critères d'une bonne solution** | Les écrire **avant** les angles, classés : ils servent d'arbitre | Les déduire après coup de l'option préférée |
| **Trois angles** | Trois avocats différents ; un angle peut contredire un autre | Trois fois la même conclusion reformulée |
| **Confrontation** | Des qualificatifs justifiés (« élevé : un traitement de plus à exploiter ») | Des notes chiffrées sans base de mesure |
| **Recommandation** | Dire **ce qui ferait changer d'avis** | Une recommandation « absolue » |
| **Options écartées** | Une raison par option, et la condition qui la rendrait valable | Supprimer les options perdantes |
| **Questions ouvertes** | Un destinataire (rôle) par question | Des questions sans propriétaire |
| **Statut** | « Proposé par IA — brouillon » jusqu'à validation | Publier avant le feu vert |

## 4. Le gabarit à copier

```markdown
# Brainstorm — {Sujet formulé comme une question}

| | |
|---|---|
| **Ticket ou epic** | PROJ-{n} |
| **Demandé par** | {rôle : architecte, développeur, PO} |
| **Rédigé le** | {AAAA-MM-JJ} — base de lecture du code : `main` `{SHA}` |
| **Statut** | Proposé par IA — brouillon, à valider |
| **Sources lues** | {ticket, spec, fichiers de code, documentation officielle (lien + date)} |

## 1. Cadre

- **Le sujet** : {reformulation en 2 ou 3 phrases}
- **Contraintes connues** : {existant, délais, règles métier, réglementation, décisions déjà prises (ADR)}
- **Ce qui ferait une bonne solution** : {3 à 5 critères, du plus important au moins important}

## 2. Angle MVP d'abord — la plus petite chose qui apporte de la valeur, vite

- **Options qui émergent** : {…}
- **Ce que cet angle conclut** : {…}

## 3. Angle risque d'abord — ce qui peut mal tourner, ce qui est irréversible, ce qu'on protège

- **Risques identifiés** : {…}
- **Ce qui est irréversible** : {…}
- **Ce que cet angle conclut** : {…}

## 4. Angle coût d'exploitation — qui maintient, qui opère, combien dans deux ans

- **Coûts récurrents par option** : {…}
- **Ce que cet angle conclut** : {…}

## 5. Confrontation

| Option | Effort | Risque | Réversibilité | Dépendances |
|---|---|---|---|---|
| A — {nom} | {faible / moyen / élevé + pourquoi} | {…} | {…} | {…} |
| B — {nom} | | | | |
| C — {nom} | | | | |

**Points de friction entre angles** :
- {où un angle recommande ce qu'un autre déconseille, et pourquoi}

## 6. Recommandation

**Option recommandée** : {…}

**Raisonnement** : {…, relié aux critères du cadre}

**Ce qui me ferait changer d'avis** :
- {fait ou mesure qui inverserait la recommandation}

## 7. Options écartées

| Option | Raison du rejet | Ce qu'il faudrait pour la reconsidérer |
|---|---|---|
| {…} | {…} | {…} |

## 8. Décisions à prendre et questions ouvertes

| # | Question | À qui | Options |
|---|---|---|---|
| Q-1 | {…} | {architecte / PO / exploitant} | {a) … / b) …} |

## 9. Suite

- {ADR à écrire, spec, stories, prototype à mesurer, ticket technique}
```

## 5. Exemple rempli

> Exemple fictif : entreprise Exemplia, produit Atlas, module facturation, ticket PROJ-123. Les chiffres sont inventés pour l'illustration.

```markdown
# Brainstorm — Avoir partiel : par lignes de facture ou par montant libre ?

| | |
|---|---|
| **Ticket ou epic** | PROJ-123 (epic PROJ-120 — Avoirs) |
| **Demandé par** | architecte |
| **Rédigé le** | 2026-10-05 — base de lecture du code : `main` `a1b2c3d` |
| **Statut** | Proposé par IA — brouillon, à valider |
| **Sources lues** | Ticket PROJ-123 ; spec fonctionnelle facturation (v1.4) ; module facturation (`Invoice`, `InvoiceLine`, `ValidateInvoice`) ; documentation officielle du moteur de base de données, section séquences (consultée le 2026-10-05) |

## 1. Cadre

- **Le sujet** : les comptables doivent pouvoir rembourser une partie d'une facture validée (retours
  d'articles, gestes commerciaux). Aujourd'hui, seule l'annulation totale existe.
- **Contraintes connues** : numérotation continue et sans trou exigée pour les documents légaux ;
  TVA calculée ligne par ligne ; la numérotation actuelle s'appuie sur une séquence native de la base ;
  environ 30 retours partiels par mois (estimation de la PO).
- **Ce qui ferait une bonne solution** : 1) conformité légale (numérotation, TVA) ; 2) un reste dû
  toujours juste sur la facture ; 3) livrable en une itération ; 4) aucun composant de plus à exploiter.

## 2. Angle MVP d'abord

- **Options qui émergent** : A) avoir par lignes et quantités de la facture d'origine ; B) avoir par
  montant libre, avec ventilation de TVA saisie ; C) annulation totale puis refacturation (l'existant,
  outillé).
- **Ce que cet angle conclut** : C ne demande presque rien mais ne répond pas au besoin. B paraît plus
  petite (un montant et un taux), mais la ventilation de TVA saisie à la main exige des contrôles. A
  réutilise le calcul de lignes existant : c'est la plus petite option **juste**.

## 3. Angle risque d'abord

- **Risques identifiés** :
  - B : erreur de ventilation de TVA saisie par l'utilisateur ; reste dû par ligne impossible à
    calculer, donc impossible d'empêcher de créditer deux fois le même article.
  - A et B : la numérotation actuelle par séquence native laisse des trous en cas d'échec ;
    l'ajouter pour les avoirs aggrave un défaut déjà présent sur les factures (14 trous sur 2 300
    factures en recette, requête du 2026-10-05).
  - C : deux documents pour un seul retour ; suivi client brouillé.
- **Ce qui est irréversible** : un avoir numéroté et envoyé ne peut plus être supprimé.
- **Ce que cet angle conclut** : A, **à condition** de corriger d'abord la numérotation (attribution à
  la validation, sans trou) — sujet à traiter par une ADR.

## 4. Angle coût d'exploitation

- **Coûts récurrents par option** :
  - A : aucun composant de plus ; une série de numérotation supplémentaire.
  - B : support utilisateur sur les erreurs de TVA ; contrôles comptables manuels.
  - C : charge de saisie double pour les comptables, à chaque retour.
- **Ce que cet angle conclut** : A, puis B plus tard si un besoin de geste commercial hors lignes
  apparaît.

## 5. Confrontation

| Option | Effort | Risque | Réversibilité | Dépendances |
|---|---|---|---|---|
| A — par lignes | moyen : écran de sélection de lignes, calcul réutilisé | faible, si la numérotation est corrigée | moyenne : un avoir validé est définitif | refonte de la numérotation (ADR + migration) |
| B — montant libre | moyen : saisie et contrôles de TVA | élevé : erreurs de TVA, double crédit possible | moyenne | aucune nouvelle |
| C — annulation + refacturation | faible | faible techniquement, élevé pour le suivi client | élevée | aucune |

**Points de friction entre angles** :
- MVP d'abord trouvait B séduisante par sa simplicité apparente ; risque d'abord la disqualifie.
- Risque d'abord impose un prérequis (numérotation) qui allonge le délai de A d'environ une itération.

## 6. Recommandation

**Option recommandée** : A — avoir par lignes et quantités, précédée de la refonte de la numérotation.

**Raisonnement** : seule option qui tient les critères 1 et 2 par construction ; le prérequis de
numérotation corrige aussi un défaut existant sur les factures.

**Ce qui me ferait changer d'avis** :
- un besoin fréquent de gestes commerciaux sans lien avec des lignes (B redeviendrait nécessaire, en
  complément) ;
- un délai réglementaire ou commercial qui interdit l'itération supplémentaire (C en transition,
  explicitement provisoire).

## 7. Options écartées

| Option | Raison du rejet | Ce qu'il faudrait pour la reconsidérer |
|---|---|---|
| B — montant libre | TVA saisie à la main ; double crédit d'un même article impossible à empêcher | Un besoin avéré de gestes commerciaux hors lignes, avec une règle de TVA fixée par la PO |
| C — annulation + refacturation | Ne répond pas au besoin ; double saisie | Uniquement comme solution transitoire datée |

## 8. Décisions à prendre et questions ouvertes

| # | Question | À qui | Options |
|---|---|---|---|
| Q-1 | Valider l'option A et l'itération supplémentaire pour la numérotation ? | PO | a) oui / b) C en transition puis A |
| Q-2 | Numérotation : compteur en base attribué à la validation, ou traitement asynchrone ? | architecte | à instruire dans une ADR |

## 9. Suite

- ADR sur la numérotation sans trou ; note de migration des compteurs (PROJ-131) ; stories du lot
  « Avoirs partiels » ; mise à jour de la spec fonctionnelle.
```

**Ce que la décision a retenu** (fictif) : la PO a validé l'option A le 2026-10-07 (Q-1) ; l'architecte a instruit Q-2 dans l'ADR-0007 ([modele-adr.md](modele-adr.md)), acceptée le 2026-10-12 ; les stories ont été rédigées ensuite ([modele-user-story.md](modele-user-story.md)).

**Ce que montre l'exemple :**

- Les **critères** sont posés avant les options, et la recommandation s'y réfère.
- Les trois angles **ne concluent pas la même chose** au départ ; la confrontation rend la friction visible.
- Un angle peut faire émerger un **prérequis** (ici, la numérotation) qui devient une ADR à part entière : une note, un sujet (P8).
- Les options écartées gardent leur **condition de retour** : si les gestes commerciaux se multiplient, on sait quoi rouvrir.

## 6. Adapter à votre contexte

- **Angles** : les trois angles conviennent à la plupart des sujets. Pour un sujet réglementé, ajoutez un angle « conformité » ; pour un sujet d'interface, un angle « expérience utilisateur ».
- **Lieu de publication** : wiki (discussion avec le métier) ou `docs/analysis/` (sujet technique). Décidez-le une fois et écrivez-le dans le fichier d'instructions du dépôt.
- **Niveau de détail** : pour un sujet court, fusionnez les sections 2 à 4 en un tableau ; gardez toujours la confrontation, la recommandation et les options écartées.
- **Durée de vie** : une note de brainstorm est figée après la décision ; ajoutez en tête « Décision prise : voir ADR-NNNN ».

## 7. Pour aller plus loin

- [../11-documentation-produite-avec-l-ia.md](../11-documentation-produite-avec-l-ia.md) — section 12, l'agent `brainstorm` et ses règles
- [modele-adr.md](modele-adr.md) — consigner la décision qui suit le brainstorm
- [modele-user-story.md](modele-user-story.md) — transformer la recommandation validée en stories
- [../04-catalogue-des-agents.md](../04-catalogue-des-agents.md) — fiche de l'agent `brainstorm`
- [../01-vision-et-principes.md](../01-vision-et-principes.md) — règle du doute (P2) et validation humaine (P13)
- [../08-bibliotheque-de-prompts.md](../08-bibliotheque-de-prompts.md) — demandes types
- [README.md](README.md) — tous les modèles
