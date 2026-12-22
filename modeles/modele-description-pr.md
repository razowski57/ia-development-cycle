# Modèle — Description de pull request

> **À qui s'adresse ce modèle** : à la personne qui ouvre une PR (et aux agents `self-review` ou `feature-implement` qui l'aident à en préparer le contenu) ; aux relecteurs qui veulent savoir quoi y trouver.
>
> **Ce que vous saurez après l'avoir lu** : quand utiliser ce gabarit, quoi mettre dans chaque section, comment le versionner dans votre dépôt, et à quoi ressemble une description complète sur un cas concret.
>
> **Temps de lecture** : 6 minutes.

## Sommaire

1. [En bref](#1-en-bref)
2. [Quand l'utiliser](#2-quand-lutiliser)
3. [Le gabarit à copier](#3-le-gabarit-à-copier)
4. [Conseils de remplissage](#4-conseils-de-remplissage)
5. [Exemple rempli](#5-exemple-rempli)
6. [Adapter à votre contexte](#6-adapter-à-votre-contexte)
7. [Pour aller plus loin](#7-pour-aller-plus-loin)

---

## 1. En bref

- Toute PR reprend **sept sections** : Contexte, Changements, Ticket lié, Tests effectués, Risques et retour arrière, Assistance IA, Checklist.
- Le gabarit est **versionné dans le dépôt**, à l'emplacement que votre forge lit automatiquement : il s'affiche à chaque ouverture de PR (G5).
- La section « Tests effectués » contient des **preuves** (« commande · résultat brut · verdict »), pas des affirmations (P11).
- La section « Assistance IA » rend visible ce qui a été produit par des agents et ce que l'humain a relu et décidé (P13).

## 2. Quand l'utiliser

- **À chaque ouverture de PR**, quel que soit le type (`feat`, `fix`, `refactor`, `docs`…).
- **Après `self-review`** : son résumé (corrigé, à décider, dette relevée, matrice de couverture) alimente directement « Tests effectués », « Risques » et « Assistance IA ».
- **Après `feature-implement` ou `bug-fix`** : la table CA → tests et la liste du non-couvert viennent de leur résumé final.

Rappels qui s'appliquent à la PR elle-même (voir [12 — Conventions Git et traçabilité](../12-conventions-git-et-tracabilite.md)) :

- **titre** au format Conventional Commits : `feat(clients): permet la modification des coordonnées d'un client` ;
- **un seul sujet** par PR ; un changement indissociable se justifie en une ligne dans « Contexte » ;
- **au moins une approbation humaine et une CI verte** avant fusion.

## 3. Le gabarit à copier

```markdown
## Contexte

<!-- Le problème ou le besoin, et POURQUOI maintenant. 2 à 5 phrases.
     Lien vers l'analyse, la spec ou l'ADR. Si la PR n'est pas mono-sujet : justifier ici, en une ligne. -->

## Changements

<!-- Ce que fait la PR, en puces, par tranche ou par couche (contrat d'API, domaine, persistance, front). -->
-
-

## Ticket lié

Refs: PROJ-

## Tests effectués

<!-- Preuves : commande · résultat brut · verdict. Une preuve non obtenue s'écrit « à vérifier ». -->
| Commande | Résultat brut (extrait) | Verdict |
|---|---|---|
| | | |

Critères d'acceptation :

| CA | Test(s) qui le couvrent | Statut |
|---|---|---|
| | | |

Non couvert (avec la raison) :
-

## Risques et retour arrière

- **Impacts** :
- **Migration de données / contrat d'API** :
- **Retour arrière** :

## Assistance IA

- **Agents utilisés** :
- **Relu par l'humain** :
- **Décisions prises par l'humain** :
- **Findings de self-review non corrigés** (à décider / dette relevée) :

## Checklist

- [ ] Titre et commits au format Conventional Commits ; footers `Refs:` présents
- [ ] PR mono-sujet (sinon : justification dans « Contexte »)
- [ ] Chaque comportement livré a un test vu rouge puis vert
- [ ] Build sans avertissement, suites du périmètre vertes, lint et types propres
- [ ] Documentation à jour (spec, ADR, commentaires de documentation, guide utilisateur si besoin)
- [ ] Aucun secret, jeton ou donnée personnelle réelle dans le diff
- [ ] `self-review` passée ; dette relevée reportée (tickets proposés si besoin)
```

## 4. Conseils de remplissage

| Section | À faire | À éviter |
|---|---|---|
| Contexte | Dire **pourquoi** maintenant ; citer l'analyse (`docs/analysis/…`), la spec ou l'ADR. | Recopier le ticket en entier. |
| Changements | Une puce par tranche ou par couche. | Lister les fichiers un par un. |
| Ticket lié | `Refs: PROJ-n`, et les tickets annexes touchés. | Oublier un second ticket qu'un commit cite en `Refs:`. |
| Tests effectués | La commande exacte, l'extrait de sortie, le verdict ; la table CA → tests ; le non-couvert. | « Tests OK ». |
| Risques et retour arrière | Migration de schéma, changement de contrat consommé par un autre composant, comportement modifié pour l'utilisateur ; comment revenir en arrière. | « Aucun risque » sans argument. |
| Assistance IA | Nommer les agents, dire ce qui a été relu ligne à ligne et ce qui ne l'a été qu'en diagonale. | Masquer l'usage d'agents, ou au contraire coller leur sortie brute. |
| Checklist | Cocher honnêtement ; une case décochée s'explique. | Tout cocher par réflexe. |

> **Agents** : un agent peut **préparer** cette description (dans un fichier de brouillon ou dans son résumé), étiquetée comme brouillon (P13). C'est l'humain qui la relit, l'ajuste et ouvre la PR (P1).

## 5. Exemple rempli

Cas fictif : **Exemplia**, produit **Atlas**, story **PROJ-123**, **PR n° 42**.

**Titre** : `feat(clients): permet la modification des coordonnées d'un client`

```markdown
## Contexte

Le service clients corrigeait jusqu'ici les coordonnées d'un client par une demande au
support. Cette PR permet à une rédactrice de modifier un client depuis sa fiche : tous les
champs sont éditables, une confirmation précède l'enregistrement et le delta est historisé.
Plan de tranches : docs/analysis/proj-123-plan-modification-client.md.

## Changements

- API : `PUT /api/customers/{id}` (remplacement complet, identifiant dans la route) ;
  réponses 200, 400, 401, 403, 404 au format Problem Details — pas de 409 (DEC-1).
- Domaine : commande de modification, validateur (e-mail ou téléphone obligatoire),
  normalisation des canaux identique à la création, handler et quatre événements de journal.
- Persistance : lecture d'un client en mode suivi ; aucune migration (DEC-3).
- Front : client d'API régénéré ; schéma de formulaire partagé entre création et
  modification (commit de refactor séparé) ; route, page et formulaire de modification ;
  bouton « Modifier » sur la fiche, masqué pour un lecteur ; libellés traduits.

## Ticket lié

Refs: PROJ-123

## Tests effectués

| Commande | Résultat brut (extrait) | Verdict |
|---|---|---|
| `<tests unitaires> tests/clients/application` | 37 réussis, 0 échec | ✅ |
| `<tests d'intégration> tests/clients/api --filtre UpdateCustomer` | 9 réussis, 0 échec | ✅ |
| `<tests front> modules/clients` | 24 réussis, 0 échec | ✅ |
| `<lint>` puis `<vérification de types>` | 0 erreur, 0 avertissement | ✅ |
| `<build> --avertissements-en-erreurs` | Build réussi | ✅ |

Critères d'acceptation :

| CA | Test(s) qui le couvrent | Statut |
|---|---|---|
| CA-123-03 | `Put_WithUnknownId_Returns404ProblemDetails`, `HandleAsync_WhenCustomerNotFound_…` | ✅ |
| CA-123-04 | `Put_AsWriter_ChangingEmail_Returns200AndPersists`, `Put_ChangingOneField_HistorisesOnlyThatDelta`, test de composant « confirmation puis envoi » | ✅ |
| CA-123-05 | `Put_RemovingAllChannels_Returns400`, `Validate_WithNoContactChannel_…` | ✅ |
| CA-123-06 | `Put_WithNoChange_DoesNotHistorise` | ⚠️ écart acté |
| CA-123-12 | test de composant « absent pour un lecteur / présent pour une rédactrice » | ✅ |

Non couvert (avec la raison) :
- CA-123-06 côté écran : un message « Aucune modification à enregistrer » remplace la
  confirmation prévue par la lettre du CA ; arbitrage de la PO du 2026-11-18, consigné
  dans le plan.

## Risques et retour arrière

- **Impacts** : nouvel endpoint d'écriture réservé au profil « rédacteur clients » ; le
  formulaire de création partage désormais son schéma (tests de création inchangés et verts).
- **Migration de données / contrat d'API** : aucune migration ; contrat OpenAPI enrichi
  (ajout seulement, pas de rupture).
- **Retour arrière** : annulation du commit de fusion ; aucun état persistant à défaire.

## Assistance IA

- **Agents utilisés** : `ticket-triage` (rapport validé), `feature-implement` + `implementer`
  (8 tranches), `review-back` / `review-front` / `review-tests` (deux passes par tranche),
  `self-review` avant la PR.
- **Relu par l'humain** : tous les tests ligne à ligne ; handler et endpoint en détail ;
  composants front en lecture rapide.
- **Décisions prises par l'humain** : DEC-1 à DEC-4 du plan ; arbitrage CA-123-06 (PO).
- **Findings de self-review non corrigés** : 1 « à décider » (libellé du bouton en anglais
  dans la traduction, à confirmer avec la PO) ; 1 dette relevée hors périmètre (recherche du
  catalogue sans garde sur filtre vide → ticket PROJ-131 proposé).

## Checklist

- [x] Titre et commits au format Conventional Commits ; footers `Refs:` présents
- [x] PR mono-sujet
- [x] Chaque comportement livré a un test vu rouge puis vert
- [x] Build sans avertissement, suites du périmètre vertes, lint et types propres
- [x] Documentation à jour (plan, description OpenAPI de l'endpoint)
- [x] Aucun secret ni donnée personnelle réelle dans le diff
- [x] `self-review` passée ; dette relevée reportée (PROJ-131 proposé)
```

## 6. Adapter à votre contexte

- **Emplacement du gabarit** : chaque forge lit un chemin conventionnel (souvent un dossier caché à la racine du dépôt). Versionnez le gabarit à cet endroit et vérifiez qu'il s'affiche à l'ouverture d'une PR ; un gabarit annoncé mais absent ne sert à rien.
- **Plusieurs gabarits** : certaines forges permettent un gabarit par type (fonctionnalité, correctif, documentation). Gardez les mêmes sections obligatoires ; ne variez que les questions de la checklist.
- **Section Assistance IA** : *décision à prendre* — obligatoire pour toute PR (recommandé : transparence, mesure de l'usage, G6) ou seulement quand un agent a produit du code. Dans les contextes réglementés, elle peut servir de trace d'audit.
- **Contrôle automatique** : un job de CI peut vérifier la présence des sections et d'une ligne `Refs:` (voir [12 — Conventions Git et traçabilité](../12-conventions-git-et-tracabilite.md), section 9).
- **Langue** : celle choisie pour les messages de commit.

## 7. Pour aller plus loin

- [12 — Conventions Git et traçabilité](../12-conventions-git-et-tracabilite.md) — titre, mono-sujet, stratégie de fusion, outillage.
- [10 — TDD et implémentation par tranches](../10-tdd-et-implementation-par-tranches.md) — traçabilité CA → tests, preuves avant « fait ».
- [09 — Revue de code assistée](../09-revue-de-code-assistee.md) — ce qui se passe après l'ouverture de la PR.
- [Modèle de plan de tranches](modele-plan-de-tranches.md) · [Modèle de rapport de triage](modele-rapport-de-triage.md) · [Modèle de matrice de couverture](modele-matrice-de-couverture.md).
