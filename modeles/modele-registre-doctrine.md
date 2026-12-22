# Modèle — Registre de la doctrine

> **À qui s'adresse ce document** : au propriétaire de la doctrine et aux mainteneurs, qui tiennent le registre ; aux référents, qui y enregistrent les dérogations de leurs projets ; à toute personne qui veut comprendre pourquoi une règle existe.
> **Ce que vous saurez après l'avoir lu** : comment tenir l'index des décisions de doctrine, rédiger une décision (ADR de doctrine), suivre les versions publiées et enregistrer les dérogations locales.
> **Temps de lecture** : 10 minutes.

## Sommaire

1. [Mode d'emploi](#mode-demploi)
2. [Gabarit de l'index des décisions](#gabarit-de-lindex-des-décisions)
3. [Gabarit d'une décision de doctrine](#gabarit-dune-décision-de-doctrine)
4. [Gabarit du registre des dérogations](#gabarit-du-registre-des-dérogations)
5. [Gabarit du suivi des versions et de l'épinglage](#gabarit-du-suivi-des-versions-et-de-lépinglage)
6. [Exemple rempli](#exemple-rempli)
7. [Adapter à votre contexte](#adapter-à-votre-contexte)
8. [Pour aller plus loin](#pour-aller-plus-loin)

---

## Mode d'emploi

Le registre vit dans le dépôt de doctrine, dossier `decisions/` (voir [21 — Gouvernance de la doctrine](../21-gouvernance-de-la-doctrine.md#4-le-registre-des-décisions-de-doctrine)). Il comprend quatre parties :

| Partie | Fichier suggéré | Contenu |
|---|---|---|
| **Index des décisions** | `decisions/README.md` | Une ligne par décision : numéro, titre, statut, date, version |
| **Décisions** | `decisions/DD-nnn-titre-court.md` | Une fiche par décision : contexte, options, décision, conséquences |
| **Registre des dérogations** | `decisions/derogations.md` | Les écarts accordés à des projets, avec échéance |
| **Suivi des versions** | `decisions/versions.md` | Versions publiées, version épinglée par projet |

Règles :

1. **Numérotation** `DD-001`, `DD-002`… sans réutilisation.
2. **Statuts** : `proposée` → `acceptée` ou `refusée` ; puis éventuellement `remplacée par DD-nnn` ou `retirée`.
3. Une décision **acceptée n'est jamais réécrite** : si elle change, une nouvelle décision la remplace et les deux se citent.
4. Chaque décision cite la **demande d'origine**, les **données** qui la justifient (findings, faux positifs, incidents) et la **version** de doctrine qui l'applique.
5. Les personnes sont désignées par leur **rôle**.
6. Une **dérogation** a toujours une **date de réexamen** (6 mois au plus).

---

## Gabarit de l'index des décisions

```markdown
# Registre des décisions de doctrine

| N° | Titre | Statut | Date | Version | Remplace / remplacée par |
|---|---|---|---|---|---|
| DD-nnn | <titre court> | proposée / acceptée / refusée / remplacée / retirée | <AAAA-MM-JJ> | <x.y.z> | <DD-nnn> |
```

---

## Gabarit d'une décision de doctrine

```markdown
# DD-nnn — <Titre court à l'infinitif ou affirmatif>

| Champ | Valeur |
|---|---|
| Statut | proposée / acceptée / refusée / remplacée par DD-nnn / retirée |
| Date | <AAAA-MM-JJ> |
| Proposée par | <rôle> |
| Décidée par | <comité de doctrine / propriétaire> |
| Avis sécurité | requis / non requis — <favorable / réservé / défavorable> |
| Type de changement | principe / droits d'agent / item de plancher / format / outillage / dérogation / autre |
| Version de doctrine | <x.y.z> |
| Demande d'origine | <lien vers le ticket ou la discussion> |

## Contexte
<Ce qui pose problème, avec des données : nombre de findings, faux positifs, incidents,
PR concernées. Ce que dit la doctrine actuelle.>

## Options étudiées
### Option A — <nom>
- Description : <…>
- Pour : <…>
- Contre : <…>

### Option B — <nom>
- Description : <…>
- Pour : <…>
- Contre : <…>

### Option C — Ne rien changer
- Pour : <…>
- Contre : <…>

## Décision
<L'option retenue et pourquoi, en quelques phrases.>

## Conséquences
- Sur les agents et skills : <fichiers modifiés>
- Sur les projets : <action requise, impact attendu sur les revues>
- Évaluations ajoutées : <identifiants des cas>
- Indicateur de suivi : <ce qu'on regardera pour savoir si la décision était bonne, et quand>

## Liens
- PR de doctrine : <n°>
- Décisions liées : <DD-nnn>
```

---

## Gabarit du registre des dérogations

```markdown
# Registre des dérogations locales

| N° | Projet | Règle concernée | Nature de l'écart | Justification | Accordée par | Date | Réexamen | Statut |
|---|---|---|---|---|---|---|---|---|
| DER-nnn | <dépôt> | <principe / item / skill> | <ajout / retrait / modification> | <raison> | <rôle> | <date> | <date ≤ 6 mois> | active / close / prolongée |
```

Rappel : les principes P1-P15 et les droits des agents ne font pas l'objet de dérogations locales (seule exception : le mandat d'autonomie de P2, ponctuel et journalisé). L'**ajout** d'items de plancher par un projet ne demande pas de dérogation, seulement une déclaration dans son fichier d'instructions du dépôt.

---

## Gabarit du suivi des versions et de l'épinglage

```markdown
# Versions publiées

| Version | Date | Type | Décisions incluses | Évaluations (rappel / précision / plancher) | Notes |
|---|---|---|---|---|---|
| <x.y.z> | <date> | majeure / mineure / correctif | <DD-nnn> | <% / % / %> | <lien changelog> |

# Épinglage par projet

| Projet | Version épinglée | Retard (versions mineures) | Référent (rôle) | Prochaine montée prévue |
|---|---|---|---|---|
| <dépôt> | <x.y.z> | <n> | <rôle> | <date> |
```

---

## Exemple rempli

### Index

```markdown
# Registre des décisions de doctrine — Exemplia

| N° | Titre | Statut | Date | Version | Remplace / remplacée par |
|---|---|---|---|---|---|
| DD-001 | Adopter les principes P1-P15 et G1-G6 | acceptée | 2027-02-01 | 0.1.0 | — |
| DD-002 | Les workers de revue n'ont jamais le droit d'écriture | acceptée | 2027-02-01 | 0.1.0 | — |
| DD-003 | Le fichier d'instructions du dépôt est obligatoire avant toute revue | acceptée | 2027-03-08 | 0.3.0 | — |
| DD-004 | Cadrer explicitement le périmètre de revue | acceptée | 2027-03-15 | 0.4.0 | — |
| DD-005 | Rendre l'item FRONT-PL-09 conditionnel | acceptée | 2027-03-22 | 0.4.1 | — |
| DD-006 | Publier les revues en résumé + un post par lot | acceptée | 2027-04-12 | 1.0.0 | — |
| DD-011 | Lancer une self-review non publiante en CI | refusée | 2027-05-03 | — | — |
| DD-012 | Ajouter l'item BACK-PL-14 « liste bornée » | acceptée | 2027-09-06 | 1.5.0 | — |
| DD-013 | Ne pas exiger de test sur les fichiers générés déclarés dans le fichier d'instructions du dépôt | acceptée | 2027-09-06 | 1.5.0 | — |
```

### Fiche de décision

```markdown
# DD-012 — Ajouter l'item BACK-PL-14 « toute lecture de collection est-elle bornée ? »

| Champ | Valeur |
|---|---|
| Statut | acceptée |
| Date | 2027-09-06 |
| Proposée par | mainteneur de la doctrine |
| Décidée par | comité de doctrine |
| Avis sécurité | requis (risque de déni de service) — favorable |
| Type de changement | item de plancher |
| Version de doctrine | 1.5.0 |
| Demande d'origine | ticket de doctrine DOC-31 |

## Contexte
En juillet et août 2027, les revues formelles des PR n° 42, n° 47 et n° 51 d'Atlas ont
produit 5 findings confirmés « lecture de collection sans limite » (modules catalogue et
clients), dont 2 🟠 majeurs. Ils ont été trouvés dans le plafond : aucun item du
back-correctness-checklist ne les cherchait. Seuil de récurrence G6 atteint
(≥ 3 findings, ≥ 2 PR, ≤ 2 mois).

## Options étudiées
### Option A — Nouvel item de plancher dans back-correctness-checklist
- Description : item BACK-PL-14 formulé en question, sévérité par défaut 🟠 majeur.
- Pour : recherché systématiquement, en self-review comme en revue formelle ; mesurable.
- Contre : un item de plus ; nouveaux findings possibles sur du code existant.

### Option B — Règle dans le skill de stack back-clean-code uniquement
- Description : bonne pratique d'écriture, sans item de revue.
- Pour : prévient à l'écriture.
- Contre : non vérifié en revue ; pas de trace dans la matrice.

### Option C — Ne rien changer
- Pour : aucun effort.
- Contre : le défaut continuera d'être trouvé au hasard.

## Décision
Option A, complétée par une mention dans back-clean-code (prévention à l'écriture).
Libellé : « Toute lecture de collection ajoutée ou modifiée est-elle bornée (pagination ou
limite explicite) ? Vérifier chaque requête de liste du diff. 🟠 majeur si non. »

## Conséquences
- Sur les agents et skills : back-correctness-checklist (nouvel item), back-clean-code
  (paragraphe), aucun changement de droits.
- Sur les projets : nouveaux findings possibles sur les endpoints de liste existants ;
  campagne bug-hunter ciblée recommandée sur Atlas.
- Évaluations ajoutées : EV-REV-BACK-012 (défaut planté), EV-REV-BACK-013 (diff propre avec
  pagination conforme).
- Indicateur de suivi : findings « liste non bornée » en revue formelle à 3 mois
  (attendu : proche de 0, car attrapés en self-review).

## Liens
- PR de doctrine : n° 18 du dépôt de doctrine
- Décisions liées : DD-004 (cadrage du périmètre : les cas anciens sont signalés comme
  préexistants, pas comme régressions)
```

### Dérogations

```markdown
# Registre des dérogations locales — Exemplia

| N° | Projet | Règle concernée | Nature de l'écart | Justification | Accordée par | Date | Réexamen | Statut |
|---|---|---|---|---|---|---|---|---|
| DER-001 | atlas-import-legacy | Retard d'épinglage (> 2 versions mineures) | Reste en 1.1.0 | Dépôt en fin de vie, retrait prévu au T1 2028 | Propriétaire de la doctrine | 2027-09-20 | 2028-03-20 | active |
| DER-002 | atlas | Item TEST-PL-07 (seuil de couverture sur lignes modifiées) | Seuil abaissé de 80 % à 60 % sur le module facturation | Code ancien sans harnais de test ; chantier de dette planifié (PROJ-210) | Référent + comité | 2027-05-17 | 2027-11-17 | active |
```

### Versions et épinglage

```markdown
# Versions publiées

| Version | Date | Type | Décisions incluses | Évaluations (rappel / précision / plancher) | Notes |
|---|---|---|---|---|---|
| 1.0.0 | 2027-04-16 | majeure | DD-006 | 84 % / 80 % / 100 % | Fin du pilote |
| 1.5.0 | 2027-09-13 | mineure | DD-012, DD-013 | 87 % / 82 % / 100 % | Nouvel item BACK-PL-14 ; correction d'un faux positif récurrent |

# Épinglage par projet

| Projet | Version épinglée | Retard (versions mineures) | Référent (rôle) | Prochaine montée prévue |
|---|---|---|---|---|
| atlas | 1.5.0 | 0 | référent catalogue | — |
| atlas-portail-clients | 1.4.2 | 1 | référent clients | 2027-09-27 |
| atlas-import-legacy | 1.1.0 | 4 | référent facturation | dérogation DER-001 |
```

---

## Adapter à votre contexte

- **Petite structure** : un seul fichier peut contenir l'index, les décisions (courtes) et les dérogations. Gardez la numérotation et les statuts.
- **Grand groupe** : un registre central et un registre par communauté de stack ; les décisions de communauté citent la décision centrale dont elles dépendent.
- **Secteur régulé** : registre horodaté et non modifiable (historique git protégé, signatures des commits) ; avis sécurité systématique ; conservation selon les durées réglementaires.
- **Sous-traitance** : un registre des dérogations par client ; les clauses contractuelles qui modifient la doctrine y sont enregistrées comme dérogations, avec la référence du contrat.

---

## Pour aller plus loin

- [21 — Gouvernance de la doctrine](../21-gouvernance-de-la-doctrine.md) : rôles, processus d'évolution, exceptions locales.
- [22 — Mesure et amélioration continue](../22-mesure-et-amelioration-continue.md) : boucle G6 et évaluations.
- [Modèle d'ADR](modele-adr.md) : le format des décisions de projet.
- [Modèle de rétrospective du pilote](modele-retrospective-pilote.md).
- [Index des modèles](README.md).
