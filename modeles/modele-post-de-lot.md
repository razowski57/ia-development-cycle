# Modèle — Post de lot de correction

> **À qui s'adresse ce document** : à l'architecte qui publie une revue sur une PR ; au développeur ou à la développeuse qui veut savoir ce qu'il doit trouver dans un lot ; à l'agent `review-coordinator` qui prépare les posts.
> **Ce que vous saurez après l'avoir lu** : ce qu'un post de lot contient, ce qu'il ne doit pas dupliquer, et comment il prépare la traçabilité finding ↔ commit.
> **Temps de lecture** : 6 minutes.

## Sommaire

1. [Quand l'utiliser](#1-quand-lutiliser)
2. [Règles à respecter](#2-règles-à-respecter)
3. [Le gabarit](#3-le-gabarit)
4. [Exemple rempli](#4-exemple-rempli)
5. [Adapter à votre contexte](#5-adapter-à-votre-contexte)
6. [Pour aller plus loin](#6-pour-aller-plus-loin)

**En bref** : un lot est un fil actif sur la PR. Il liste ses findings avec une description courte, porte la solution retenue et le contrat de mise en œuvre consolidé, pose les barrières (options écartées), et dit la traçabilité attendue (`Corrige:`).

---

## 1. Quand l'utiliser

- Après le tri et le **go explicite** de l'architecte, sur le contenu **et** le découpage.
- Un post par lot, publié comme **fil séparé, actif**, après le post résumé (non bloquant), dans l'ordre de traitement.
- Pour les passes suivantes d'une revue, avec des identifiants préfixés (`P2-L1`, `P2-SEC-1`).

---

## 2. Règles à respecter

- **Un lot** = des findings dont la correction **se décide et se livre ensemble** (même cause, même conception, même zone). Les tests vont avec le code qu'ils gardent.
- Chaque finding porte une **description courte pour un humain** : le fait et sa conséquence, sans jargon. Le **détail** (extrait, scénario, options complètes) reste dans le post résumé : **ne pas le dupliquer**.
- Le lot porte la **solution retenue** et le **contrat de mise en œuvre consolidé**, avec les **options écartées en une ligne** (barrières).
- Dire les **dépendances** (« après L1 ») quand l'ordre compte.
- Rappeler l'attente **`Corrige: <DIM-n>`**, un footer par finding, et la consigne : **tout écart au contrat se dit dans ce fil avant de coder**.
- Seuls les findings à corriger dans **cette** PR : **la dette ne fait pas de lot**.
- Publication : fil général de la PR (non ancré sur une ligne), statut **actif**. Sans forge joignable : texte prêt à coller, et dire que rien n'a été publié.
- La publication est un geste humain, ou une action distincte déclenchée par l'humain qui ne reçoit que ce texte validé ; jamais l'agent qui a lu le diff.

---

## 3. Le gabarit

````markdown
## <L<n> | P<k>-L<n>> · <intitulé du lot> — <n> finding(s)

<!-- Facultatif : **Dépendance** : à traiter après <L<m>> (<raison>). -->

### Findings couverts

| ID | Sévérité | Description |
|---|---|---|
| <DIM-n> | <🔴 bloquant> | <2 à 4 lignes : le fait et sa conséquence concrète, sans jargon. Détail complet : post résumé.> |
| <DIM-n> | <🟡 mineur> | <…> |

### Solution retenue

<Une à trois phrases : ce qui est retenu, et pourquoi contre les autres options.>

### Contrat de mise en œuvre

- **Fichiers** : <…>
- **Écarté, ne pas y revenir** : <option> (<raison>) · <option> (<raison>)
- **Invariant à préserver** : <…>
- **Ne pas toucher** : <…>
- **Tests attendus** : <…, dont le test qui échoue avant la correction>
- **Ce qui invaliderait ce choix** : <…> — si vous le constatez, dites-le **dans ce fil avant de coder**.

### Traçabilité attendue

Chaque commit de ce lot porte un footer par finding fermé, sur sa propre ligne :

```text
Corrige: <DIM-n>
Corrige: <DIM-n>
Refs: <ticket>
```

Répondez dans ce fil : **fait** (SHA des commits) / **écarté** (raison) / **question**. Le fil se résout quand chaque finding a son commit ou son écartement motivé.
````

---

## 4. Exemple rempli

> **Exemple fictif** (Exemplia, produit Atlas, PR n° 42, ticket PROJ-123).

````markdown
## L1 · La réactivation passe par l'entité — 4 findings

### Findings couverts

| ID | Sévérité | Description |
|---|---|---|
| BACK-1 | 🔴 bloquant | Après une réactivation, le client reste considéré comme archivé : il reste dans la liste des archivés et ne peut plus être archivé à nouveau. La fonctionnalité ne marche dans aucun cas. |
| ARCH-2 | 🟠 majeur | La règle « ce client est-il archivé ? » est écrite dans le traitement au lieu de l'entité, contrairement à l'ADR 0007 ; le prochain écran qui en aura besoin la réécrira autrement. |
| TEST-1 | 🟠 majeur | Le refus de réactiver un client qui n'est pas archivé n'est couvert par aucun test. |
| BACK-3 | 🟡 mineur | Si l'utilisatrice abandonne la requête, la lecture du nom de l'auteur continue quand même en base. |

### Solution retenue

Une méthode d'entité `tenterReactivation`, symétrique de `tenterArchivage` : l'entité refuse un client actif et vide ses quatre champs d'archivage. Le traitement ne lit plus l'état lui-même. C'est l'application directe de l'ADR 0007.

### Contrat de mise en œuvre

- **Fichiers** : `back/clients/domaine/Client`, `back/clients/application/ReactiverClientHandler`, tests de l'entité, du traitement et d'intégration.
- **Écarté, ne pas y revenir** : compléter `effacerArchivage` en gardant le test d'état dans le traitement (la règle resterait sans domicile) · mise à jour directe en base (contourne l'entité et l'historisation).
- **Invariant à préserver** : un client actif n'a aucun des quatre champs d'archivage renseigné.
- **Ne pas toucher** : `tenterArchivage`, le schéma de base (aucune migration).
- **Tests attendus** : `tenterReactivation` sur un client archivé vide les 4 champs et rend vrai (rouge avant correction) ; sur un client actif rend faux ; traitement → 409 `CLIENT_NON_ARCHIVE` sur un client actif ; intégration : réactiver puis archiver à nouveau réussit ; le jeton d'annulation est transmis à la lecture de l'auteur.
- **Ce qui invaliderait ce choix** : une règle demandant de conserver l'historique du dernier archivage sur la fiche — si vous la trouvez, dites-le **dans ce fil avant de coder**.

### Traçabilité attendue

```text
Corrige: BACK-1
Corrige: ARCH-2
Corrige: TEST-1
Corrige: BACK-3
Refs: PROJ-123
```

Répondez dans ce fil : **fait** (SHA des commits) / **écarté** (raison) / **question**. Le fil se résout quand chaque finding a son commit ou son écartement motivé.
````

Exemple de lot de passe suivante, plus court :

````markdown
## P2-L1 · L'assertion du test d'intégration vérifie l'état complet — 1 finding

| ID | Sévérité | Description |
|---|---|---|
| P2-TEST-1 | 🟡 mineur | Le nouveau test « réactiver puis archiver » ne vérifie que le statut HTTP ; il passerait même si le second archivage n'était pas enregistré. |

**Correction :** vérifier aussi que la date d'archivage est renseignée après le second archivage.

```text
Corrige: P2-TEST-1
Refs: PROJ-123
```
````

---

## 5. Adapter à votre contexte

- **Forge sans statut de fil** : préfixez le titre `[À TRAITER] L1 — …`, que le correcteur remplace par `[TRAITÉ] L1 — …` ; ou utilisez une case à cocher par lot dans la description de la PR. Écrivez la convention dans le fichier d'instructions du dépôt.
- **Forge qui ne bloque pas le merge sur les fils ouverts** : la règle « aucun lot actif au merge » devient une vérification humaine de l'approbateur, ou une vérification outillée en CI.
- **Lots très petits** : regroupez les mineurs indépendants dans un lot « finitions » plutôt que d'ouvrir un fil par mineur ; gardez séparé tout ce qui touche la sécurité.

---

## 6. Pour aller plus loin

- [`../09-revue-de-code-assistee.md`](../09-revue-de-code-assistee.md) — § 14 (lots), § 15 (publication), § 17 (côté correcteur)
- [`modele-reponse-fil-de-revue.md`](modele-reponse-fil-de-revue.md) — la réponse du correcteur dans ce fil
- [`../12-conventions-git-et-tracabilite.md`](../12-conventions-git-et-tracabilite.md) — footers `Corrige:` et `Refs:`
