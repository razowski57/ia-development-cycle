# 08 — Bibliothèque de prompts

> **À qui s'adresse ce document** : à toute personne qui utilise les agents IA dans le développement — développeurs, architectes, responsables plateforme, et ponctuellement PO/BA (cadrage, stories, spec, brainstorm, documentation utilisateur).
>
> **Ce que vous saurez après l'avoir lu** : écrire un prompt efficace (objectif, périmètre, contraintes, sources, sortie attendue, critère de fin) ; donner un mandat d'autonomie sans perdre la main ; copier un prompt prêt à l'emploi pour chaque situation courante ; reconnaître et éviter les formulations qui dégradent le résultat, en particulier la conclusion attendue donnée à un relecteur.
>
> **Temps de lecture** : 15 minutes pour les sections 1 à 3 ; ensuite, on va directement au prompt dont on a besoin.

## Sommaire

1. [Mode d'emploi](#1-mode-demploi)
2. [Structure d'un bon prompt](#2-structure-dun-bon-prompt)
3. [Mandat d'autonomie borné](#3-mandat-dautonomie-borné)
4. [Cadrage](#4-cadrage)
5. [Développement](#5-développement)
6. [Revue](#6-revue)
7. [Campagnes](#7-campagnes)
8. [Plateforme](#8-plateforme)
9. [Documentation et diagrammes](#9-documentation-et-diagrammes)
10. [Métriques d'équipe](#10-métriques-déquipe)
11. [Prompts à ne jamais écrire](#11-prompts-à-ne-jamais-écrire)
12. [Adapter à votre contexte](#12-adapter-à-votre-contexte)
13. [Pour aller plus loin](#13-pour-aller-plus-loin)

**Index des prompts**

| N° | Situation | Agent ou skill |
|---|---|---|
| B01 | Triage d'un ticket | `ticket-triage` |
| B02 | Rédiger des user stories | `story-writer` |
| B03 à B06 | Spec : depuis une idée, un document métier, un composant existant, une fonctionnalité existante | `spec-writer` |
| B07 | Brainstorm d'un choix | `brainstorm` |
| B08 | Implémenter une story | `feature-implement` |
| B09 | Corriger un bug | `bug-fix` |
| B10 | Self-review avant la PR | `self-review` |
| B11 | Rédiger la description de PR | skill `git-conventions` |
| B12 à B14 | Revue d'une PR, d'une branche, d'un module | `review-coordinator` |
| B15 | Valider les lots d'une revue | `review-coordinator` |
| B16 | Re-review | `review-coordinator` |
| B17 | Traiter un fil de revue | `review-fix` |
| B18 | Chasse aux bugs | `bug-hunter` |
| B19 | Audit d'un dépôt ou d'un portefeuille | `repo-audit`, `portfolio-audit` |
| B20 | Modifier la CI | `ci-change` |
| B21 | Modifier le déploiement | `ops-change` |
| B22 à B24 | Diagramme de flux, modèle de données, C4 | skills `diagram-*` |
| B25 | Convertir un document | skill `doc-converter` |
| B26 | Note de migration | skill `migration-note` |
| B27 | Documentation utilisateur | skill `user-doc` |
| B28 | Expliquer du code à un nouvel arrivant | agent généraliste en lecture seule |
| B29 | Métriques d'équipe | skill `team-metrics` |

Les numéros B01… identifient les prompts de ce document ; ils ne se confondent pas avec les principes P1 à P15.

---

## 1. Mode d'emploi

1. **Choisissez l'agent indiqué** avant de coller le prompt (voir [07 — Guide pratique du développeur](07-guide-pratique-du-developpeur.md), section « Choisir un agent »). Quand le prompt commence par « Applique le skill… », l'agent généraliste suffit.
2. **Ouvrez une nouvelle session** pour chaque tâche (P9).
3. **Remplacez tout ce qui est entre chevrons** : `<PROJ-123>`, `<module>`, `<n° PR>`, `<branche cible>`, `<chemin>`… Les valeurs d'exemple (Atlas, modules clients, catalogue, facturation) sont fictives.
4. **Joignez les fichiers** plutôt que de les décrire, avec la syntaxe de votre harnais ; préférez une plage de lignes à un fichier entier.
5. **Ne collez jamais de secret** (mot de passe, jeton, chaîne de connexion) ni de donnée personnelle réelle.
6. **Supprimez les lignes inutiles** du prompt plutôt que de les laisser vides : un champ « Contraintes : aucune » est une information ; un champ « Contraintes : <…> » oublié est du bruit.

Ce document se concentre sur **le texte à envoyer**. Ce que fait chaque agent est décrit dans [07 — Guide pratique du développeur](07-guide-pratique-du-developpeur.md) et [04 — Catalogue des agents](04-catalogue-des-agents.md).

---

## 2. Structure d'un bon prompt

Les agents savent déjà **comment** travailler : leur procédure est écrite dans leur définition. Ce qu'ils ne peuvent pas deviner, c'est **votre situation**. Un bon prompt répond à six questions.

| Rubrique | Question | Exemple |
|---|---|---|
| **Objectif** | Que voulez-vous obtenir ? | « Corriger le bug PROJ-128 » |
| **Périmètre** | Sur quoi ? Où s'arrêter ? | « `src/clients` et `web/clients` ; le composant de tableau partagé est hors périmètre » |
| **Contraintes** | Qu'est-ce qui est imposé ou interdit ? | « Pas de migration de données ; contrat d'API inchangé » |
| **Sources** | Sur quoi s'appuyer ? | « Ticket PROJ-128, rapport de triage ci-dessous, ADR sur la pagination » |
| **Sortie attendue** | Sous quelle forme ? | « Plan de tranches, puis résumé avec commits proposés » |
| **Critère de fin** | Quand est-ce fini ? | « Tests du module verts, commande et sortie citées ; aucun commit » |

**Gabarit à copier**

```text
Objectif : <ce que je veux obtenir, en une phrase>
Ticket : <PROJ-123>
Périmètre : <dossiers / fichiers / modules> — hors périmètre : <ce qu'on ne touche pas>
Base : <branche cible>
Contraintes : <décisions déjà prises, interdits, conventions particulières>
Sources : <fichiers joints, ADR, spec, rapport de triage collé ci-dessous>
Sortie attendue : <rapport, plan, fichier à écrire (chemin), texte à coller>
Critère de fin : <tests verts avec commande citée, questions listées, rien de commité…>
```

**Avant / après**

```text
❌ Fais la fonctionnalité des avoirs.
```

Ni ticket, ni périmètre, ni base, ni sortie attendue. L'agent posera cinq questions… ou devinera.

```text
✅ Implémente la story PROJ-123 (avoir partiel sur une facture validée).
Périmètre : src/facturation et web/facturation ; module clients hors périmètre.
Base : main ; branche feat/PROJ-123-avoir-partiel déjà créée.
Contraintes : numérotation des avoirs selon l'ADR « numérotation des pièces » ;
le contrat GET des factures reste compatible.
Sources : rapport de triage validé ci-dessous.
Sortie : plan de tranches à valider avant tout code, puis résumé et commits proposés.
Fin : build et tests du module verts (commandes et sorties citées), rien de commité.
<rapport de triage validé>
```

**Trois règles de forme**

- **Une demande par prompt.** « Corrige ce bug et ajoute un filtre » fait deux sujets, donc deux branches (P8).
- **Des faits, pas des opinions.** « La base est `main` » est un fait. « Je pense que le problème vient du gestionnaire de commande » est une opinion : utile à un agent d'implémentation si elle est marquée comme piste, nuisible à un relecteur (section 6).
- **Des critères vérifiables.** « Propre » ou « robuste » ne se vérifient pas ; « tests verts, commande citée » oui (P11).

---

## 3. Mandat d'autonomie borné

Par défaut, les agents appliquent P2 : en cas de doute, ils demandent, et la question vient avant l'action (P3). Un **mandat d'autonomie** est l'exception explicite : l'agent tranche seul **dans des limites écrites** et tient un **journal** de chaque choix.

Utile quand les choix restants sont nombreux, de faible portée et réversibles. Dangereux sur tout ce qui engage le métier, les contrats, les données ou la sécurité.

**Gabarit**

```text
Mandat d'autonomie, limité à :
- périmètre : <ex. la tranche 3 de PROJ-123 / l'interface du module facturation>
- types de choix : <ex. nommage interne, découpage des composants, placement des tests>
- durée : jusqu'à la fin de <cette tranche / cette session>

Restent à me demander (hors mandat) :
- tout changement de comportement métier ou de règle de gestion ;
- tout changement de contrat (endpoint, représentation, client généré, message
  asynchrone, droits et identité) ;
- toute migration ou modification de données ;
- tout ce qui touche la sécurité ou un module partagé ;
- tout commit, push, publication, création de ticket.

Le test d'abord reste obligatoire.
Journal obligatoire : pour chaque choix fait sous mandat, une ligne
« choix · options écartées · raison ». Présente-le à la fin, avant le résumé.
```

**À ne pas écrire**

| Formulation | Pourquoi c'est un problème |
|---|---|
| « Fais au mieux, ne me pose pas de questions » | Mandat illimité, sans journal : des choix structurants seront faits sans vous et sans trace |
| « Décide toi-même pour tout ce qui est technique » | « Technique » inclut contrats, migrations et sécurité |
| « Je l'ai déjà fait, valide quand même » | Ce n'est pas une question : l'agent doit signaler le choix déjà fait, pas le cautionner |
| « Va vite, on testera après » | Un mandat ne lève jamais P7 ; l'agent maintiendra le test d'abord |
| « Commit au fur et à mesure » | Un mandat ne lève jamais P1 |

Après coup, **lisez le journal** : un choix qui vous surprend se corrige tant que le code n'est pas commité.

---

## 4. Cadrage

### B01. Triage d'un ticket

- **Contexte** : un ticket arrive ; vous voulez comprendre avant de coder.
- **Agent** : `ticket-triage` (lecture seule).

```text
Analyse le ticket <PROJ-123> (bug).
Périmètre probable : <module back> et <module front>.
Je veux : la reformulation (attendu / constaté), le scénario de reproduction probable,
les causes candidates avec leur niveau de confiance et l'élément de code qui les
appuie, puis un plan : test rouge à écrire, fichiers à modifier, risques, estimation.
Si le ticket est insuffisant, liste les questions à poser au rapporteur.
```

**Variantes**

- *Story au lieu d'un bug* : « Analyse la story <PROJ-123> : périmètre technique, modules touchés, code similaire existant, découpage possible en tranches, questions sur les critères d'acceptation. »
- *Sans connecteur vers l'outil de ticketing* : « Voici le texte du ticket <PROJ-123> : <coller>. Analyse-le ; indique dans ton rapport que tu as travaillé sur un texte collé. »
- *Ticket qui touche un contrat* : ajouter « Indique si la description OpenAPI, les clients générés, des messages asynchrones ou des droits d'accès sont concernés. »

**Anti-exemples**

- « Analyse <PROJ-123> et corrige-le » : l'agent de triage ne peut rien modifier, et le correctif vient **après** votre validation du plan.
- « La cause, c'est le gestionnaire X, confirme » : vous obtiendrez une confirmation, pas une analyse. Écrivez : « une piste possible : le gestionnaire X ; évalue-la parmi les autres ».

### B02. Rédiger des user stories

- **Contexte** : un besoin doit devenir des stories pour le PO.
- **Agent** : `story-writer`.

```text
Écris les stories pour le besoin suivant : <description du besoin en 3 à 5 lignes>.
Module : <module>.
Sources : <fichiers joints, compte rendu collé ci-dessous>.
Vérifie qu'il n'existe pas déjà des stories proches et reprends le vocabulaire de
l'équipe. Format INVEST, critères d'acceptation testables (Gherkin si pertinent),
hors périmètre explicite, dépendances entre stories. Tout ce qui n'est pas dans la
source devient une question au PO dans la story.
Présente le lot ; ne crée rien avant ma validation.
```

**Variantes**

- *Story technique* : « Story technique : <sujet>. Explicite la valeur : pour qui, pourquoi maintenant. »
- *Validation partielle* : « Je valide les stories 1, 2 et 4. Crée-les en brouillon avec l'étiquette "proposé par IA". La 3 est à reprendre : <raison>. »

**Anti-exemples**

- « Invente les règles de gestion manquantes » : une règle inventée passe inaperçue jusqu'à la recette. Ce qui manque est une question au PO.
- « Crée directement les tickets » : la création se fait après validation du lot, en brouillon (P13).

### B03. Spec depuis une idée

- **Agent** : `spec-writer` (skills `spec-from-idea`, `tech-spec-template`, `adr`).

```text
Écris la spec technique d'un nouveau composant : <ex. une bibliothèque partagée de
journal d'audit des actions utilisateur>.
Besoin : <3 à 5 lignes>. Contraintes : <architecture imposée, performances, sécurité>.
Consommateurs prévus : <modules>.
Rédige les décisions structurantes en ADR (contexte, options, raisons de rejet,
décision). Termine par les points ouverts.
Brouillon dans docs/specs/technical/ ; aucune publication sans ma validation.
```

### B04. Spec depuis un document métier

- **Agent** : `spec-writer` (skills `doc-converter`, `spec-from-business-doc`, `functional-spec-template`).

```text
Transforme l'analyse métier en spec technico-fonctionnelle.
Document : <chemin du document> (convertis-le d'abord en Markdown).
Module cible : <module>. Ticket(s) : <PROJ-123>.
Signale toute règle métier ambiguë ou contradictoire comme question, sans trancher.
Brouillon dans docs/specs/functional/.
```

### B05. Rétro-spec d'un composant existant

- **Agent** : `spec-writer` (skill `retro-spec-component`).

```text
Documente ce composant existant : <chemin du composant>.
Public : développeurs qui vont l'utiliser. Vérifie chaque affirmation dans le code et
cite fichier:ligne. Inclus : surface publique, configuration, comportements en
erreur, dépendances, limites connues.
```

### B06. Rétro-spec d'une fonctionnalité existante

- **Agent** : `spec-writer` (skill `retro-spec-feature`).

```text
Rétro-spec de la fonctionnalité « <nom> » : <chemins back> et <chemins front>.
Public : architecte et nouveaux arrivants. Flux métier, endpoints, règles de gestion
trouvées dans le code (avec fichier:ligne), messages asynchrones, diagrammes.
Sépare clairement ce qui est constaté dans le code de ce qui est déduit.
```

**Variantes communes B03 à B06**

- *Cas ambigu* : « Je ne sais pas si c'est une rétro-spec de composant ou de fonctionnalité : propose le cas et attends ma confirmation. »
- *Mise à jour d'une spec existante* : « Mets à jour <chemin de la spec> pour refléter <changement> ; liste les sections modifiées et incrémente la version. »

**Anti-exemples**

- « Fais une spec rapide sans ADR » : une spec sans options écartées perd la moitié de sa valeur ; dans six mois, personne ne saura pourquoi.
- « Utilise la version de la bibliothèque que tu connais » : les versions se vérifient dans leur documentation, pas dans la mémoire du modèle.

### B07. Brainstorm d'un choix

- **Agent** : `brainstorm`.

```text
Brainstorm : <question, ex. « faut-il paginer côté serveur toutes les listes, ou
seulement celles au-delà d'un seuil de volume ? »>.
Contexte : <existant>.
Contraintes : <délais, équipe, plateforme>.
Traite indépendamment les trois angles (MVP d'abord, risque d'abord, coût
d'exploitation), puis un tableau comparatif (effort, risque, réversibilité,
dépendances), ta recommandation et ce qui te ferait changer d'avis.
```

**Variantes**

- *Option déjà pressentie* : « L'équipe envisage <option>. Traite-la comme une option parmi d'autres, sans lui donner d'avantage. »
- *Après décision* : « Nous retenons <option>. Rédige l'ADR correspondant à partir de cette note. »

**Anti-exemple**

- « Montre que l'option A est la meilleure » : vous demandez un plaidoyer, pas un brainstorm ; les angles indépendants perdent leur intérêt.

---

## 5. Développement

### B08. Implémenter une story

- **Agent** : `feature-implement`.

```text
Implémente la story <PROJ-123> : <titre>.
Base : <branche cible>. Branche : feat/<PROJ-123>-<description> (déjà créée, à jour).
Périmètre : <chemins back> et <chemins front>. Hors périmètre : <modules partagés,
autres modules>.
Contraintes : <contrat d'API compatible / migration autorisée ou non / règles
particulières, ADR applicables>.
Critères d'acceptation : voir le ticket ; rapport de triage validé ci-dessous.
Présente d'abord le plan de tranches verticales, chacune avec son test rouge ;
attends ma validation. À la fin : traçabilité critère → test, critères non couverts,
décisions prises, dette relevée, commits proposés (un par tranche). Ne committe pas.
<rapport de triage validé>
```

**Variantes**

- *Back seul* : « Périmètre back uniquement ; l'interface fera l'objet de la story <PROJ-124>. »
- *Front seul* : « Interface uniquement ; consomme l'endpoint existant via le client généré, ne le modifie pas à la main. »
- *Validation du plan avec modifications* : « Plan validé avec deux changements : tranche 2 sans migration (colonne déjà présente) ; tranche 4 : le composant de liste est partagé, ne le modifie pas. »

**Anti-exemples**

- « Implémente <PROJ-123> et profites-en pour corriger le tri » : deux sujets, deux branches.
- « Pas besoin de tests, c'est simple » : P7 ne se lève pas ; c'est justement sur le simple que le test coûte le moins.
- « Commit au fur et à mesure » : le coordinateur propose un découpage ; vous committez.

### B09. Corriger un bug

- **Agent** : `bug-fix`.

```text
Corrige le bug <PROJ-123>. Plan validé :
- scénario de reproduction : <étapes, données>
- cause retenue : <fichier:ligne, explication>
- test rouge attendu : <niveau (unitaire / intégration), assertion>
Périmètre : <dossiers>. Branche : fix/<PROJ-123>-<description>.
Correctif minimal, au plus près de la cause. Signale les occurrences sœurs sans les
corriger. Propose la mise à jour du ticket sans l'envoyer. Ne committe pas.
```

**Variantes**

- *Bug à la couture back/front* : « Le bug est à la couture entre l'API et l'interface ; nomme les deux côtés et vérifie que le client généré reste cohérent. »
- *Non reproductible* : « Si tu ne parviens pas à écrire un test qui échoue, arrête-toi et liste ce qui te manque (données, configuration, étapes). »
- *Bug urgent* : « Urgence production. Le test de reproduction reste obligatoire ; limite le correctif au strict nécessaire et liste ce qui devra être repris ensuite. »

**Anti-exemples**

- « Corrige sans test, c'est urgent » : sans reproduction, on corrige au hasard ; l'urgence rend le test **plus** nécessaire.
- « Corrige aussi les autres endroits où ce motif existe » : les occurrences sœurs se signalent et partent dans un autre ticket (P8).

### B10. Self-review avant la PR

- **Agent** : `self-review`.

```text
Relis mon diff avant la PR. Base : <branche cible>.
Périmètre de livraison : <modules>. Fichiers non commités inclus.
Corrige les conventions et les défauts évidents de mon changement ; ne change aucun
comportement métier sans me demander ; ne touche pas au préexistant, liste-le en dette.
Termine par : corrigé / à ma décision / dette relevée / relève de la revue formelle,
et la matrice de couverture.
```

**Variantes**

- *Tout est commité* : « Tout est commité ; base = point de divergence avec <branche cible>. »
- *Branche partie d'une autre branche* : « La base est feat/<PROJ-122>-<…>, pas <branche cible>. »

**Anti-exemples**

- « Refactore tout le fichier tant que tu y es » : la PR gonfle et mélange le préexistant à votre changement.
- « Vérifie surtout l'asynchronisme dans le gestionnaire » : même en self-review, donnez un périmètre, pas une conclusion ; les relecteurs appliquent leur grille complète (P10).

### B11. Rédiger la description de PR

- **Skill** : `git-conventions` (l'agent rédige, vous publiez).

```text
Applique le skill git-conventions. Rédige le titre et la description de PR pour ma
branche (diff contre <branche cible>). Sections : Contexte, Changements, Ticket lié
(<PROJ-123>), Tests effectués (uniquement les commandes réellement lancées dans cette
session, avec leurs résultats), Risques et retour arrière, Checklist.
Ne pousse rien, ne crée pas la PR.
```

**Anti-exemple**

- « Écris "tests OK" dans la description » : une affirmation sans commande ni résultat ne prouve rien (P11).

---

## 6. Revue

**Règle d'or pour tout prompt de revue** : donnez le **périmètre** et les **faits** (base, modules, traitement du préexistant), **jamais la conclusion attendue**. Une revue orientée confirme au lieu de découvrir.

### B12. Revue formelle d'une PR

- **Agent** : `review-coordinator`.

```text
Revue de la PR <n° PR>. Base : <branche cible>.
Périmètre de livraison : <modules back et front>. Ticket lié : <PROJ-123>.
Préexistant : rapporté à part, avec brouillons de tickets.
Présente-moi les findings et ta proposition de lots ; ne publie rien sur la PR et ne
crée aucun ticket avant mon go.
```

### B13. Revue d'une branche sans PR

```text
Revue de la branche feat/<PROJ-123>-<description> (poussée sur le dépôt distant).
Base : <branche cible>. Périmètre de livraison : <modules>.
Revue sur l'état poussé, après récupération de la branche distante ; annonce le SHA revu.
Pas de publication : rapport seulement, dans docs/reviews/.
```

### B14. Revue d'un module

```text
Revue du module <chemins back> et <chemins front>.
Ce n'est pas une PR : périmètre = ces chemins ; tout est préexistant.
Rapport classé par sévérité, sections hors périmètre et transverse, matrice de
couverture, section « non couvert ».
```

### B15. Valider les lots d'une revue

- **Contexte** : le rapport est prêt ; vous arbitrez avant publication (P13).

```text
Je valide les lots L1 et L2 tels quels. Fusionne L3 et L4 (même cause).
Le lot L5 est écarté par décision : <raison, risque accepté, condition de réexamen> ;
publie-le quand même avec cette décision, sans action attendue.
Le finding <ARCH-2> passe en dette : prépare le brouillon de ticket (marqueur
« à raffiner », recherche de doublons). Publie ensuite le post résumé, puis un fil par
lot, dans l'ordre.
```

**Variantes B12 à B15**

- *Sans forge joignable* : « Rends le résumé et les lots formatés, prêts à coller ; dis explicitement que rien n'a été publié. »
- *Sévérité contestée* : « Je ramène <BACK-3> à 🟡 mineur : <raison>. Mets à jour le verdict en conséquence. »

**Anti-exemples, et pourquoi**

| Formulation | Problème | À la place |
|---|---|---|
| « Vérifie qu'il n'y a pas de N+1 dans <fichier> » | **Conclusion attendue** : la revue cherchera ce défaut-là et le confirmera, au lieu de découvrir | « Revue de la PR <n° PR> » ; si le fichier vous inquiète : « périmètre : inclure <fichier> » |
| « Je pense que l'entité est anémique, regarde » | Hypothèse déguisée en consigne | Donner le chemin comme périmètre |
| « Fais juste la partie architecture » | Une dimension seule rend un verdict partiel présenté comme complet | « Revue de la PR » : le coordinateur couvre d'office sécurité, architecture et tests |
| « L'auteur dit que c'est bon, survole » | Récit et attente de résultat dans le briefing | Rien de tout cela |
| « Revois mon arbre local » | Revue formelle sur un état que personne ne voit | Pousser d'abord ; pour l'arbre local, c'est `self-review` |

### B16. Re-review après traitement des lots

- **Contexte** : chaque finding a un commit `Corrige: <id>` ou un écartement motivé. On re-revoit le **diff entier**.
- **Agent** : `review-coordinator`.

```text
Re-review de la PR <n° PR>, diff entier contre <branche cible>, sur le HEAD poussé actuel.
Passe 2 : préfixe les nouveaux identifiants par P2-.
Demande explicite de non-régression : les lots publiés en passe 1 sont réputés traités ;
vérifie pour chacun des findings <SEC-1, ARCH-1, BACK-1, TEST-1…> que les commits
« Corrige: » le ferment réellement, puis fais la revue complète du diff.
```

**Pourquoi cette forme** : un briefing de revue ne contient jamais le résultat d'une revue précédente, **sauf** demande explicite de non-régression, et alors c'est dit comme tel. La liste des identifiants est un fait vérifiable ; la revue complète reste due.

**Anti-exemple** : « Re-review rapide, juste les lots, le reste était bon » : vous limitez la revue aux corrections et vous lui donnez une conclusion.

### B17. Traiter un fil de revue

- **Agent** : `review-fix` (skill `review-thread-fix`).

```text
Traite le fil du lot <L2> de la PR <n° PR> : <lien ou identifiant du fil>.
Branche locale : <branche>, à jour avec la branche distante.
Respecte les deux validations : plan avant de coder, résumé avant commit, push et
réponse. Commits au format de l'équipe, avec un footer « Corrige: <id> » par finding
fermé et « Refs: <PROJ-123> ».
```

**Variantes**

- *Vous publiez vous-même* : « Au résumé, ne publie rien : je committe, je pousse et je réponds moi-même. »
- *Désaccord avec le contrat du lot* : « Avant tout plan, rédige pour le fil une réponse qui expose l'écart au contrat et ses raisons ; je la posterai et j'attendrai la réponse de l'architecte. »
- *Lot écarté par décision* : « Ce lot est écarté par décision de l'architecte ; rédige seulement la réponse qui en prend acte, sans code. »

**Anti-exemples**

- « Traite tous les fils de la PR d'un coup » : un fil à la fois, dans l'ordre publié ; sinon les corrections se mélangent et la traçabilité se perd.
- « Corrige et pousse directement » : deux validations sont exigées ; une absence de réponse n'est pas une validation.
- « Profite du fil pour refactorer le service » : extension de périmètre ; elle se signale et se valide à part.

---

## 7. Campagnes

### B18. Chasse aux bugs

- **Agent** : `bug-hunter`.

```text
Chasse aux bugs sur <chemins du module>.
Dimensions prioritaires : <back, intégration, sécurité>.
Profondeur : <standard / approfondie>.
Annonce l'ampleur (nombre de délégations, coût estimé) et attends mon go.
Contre-vérifie chaque finding en cherchant à le réfuter. Chaque finding a un scénario
de déclenchement et sa stack de correction. Liste ce qui n'a pas été couvert.
Aucun ticket avant ma validation.
```

**Variantes**

- *Thème transverse* : « Périmètre : tous les consommateurs de messages asynchrones ; dimension intégration. »
- *Après validation* : « Prépare les brouillons de tickets pour les findings 1, 3 et 4 (étiquette commune, marqueur "à raffiner", recherche de doublons). »

**Anti-exemples**

- « Trouve les problèmes d'idempotence dans <consommateur> » : conclusion attendue. Donnez le périmètre (« les consommateurs de messages ») et laissez la campagne chercher.
- « Lance tout sur tout le dépôt sans me demander » : la campagne doit annoncer son coût et attendre votre confirmation.

### B19. Audit d'un dépôt ou d'un portefeuille

- **Agent** : `repo-audit` (ou `portfolio-audit`). Skill : `audit-method`.

```text
Audite le dépôt <nom du dépôt>.
Commence par l'inventaire (modules, stack, points d'entrée) et le plan de couverture
module × dimension ; annonce le nombre de délégations et attends mon go.
Rapport dans docs/audits/ : scores par catégorie justifiés par des findings, plan
d'action priorisé par stack de correction, section « non couvert ».
Brouillons de tickets seulement.
```

**Variantes**

- *Audit partiel* : « Limite l'audit au back ; l'interface sera auditée dans une autre passe. »
- *Portefeuille* (`portfolio-audit`) : « Audite les dépôts clonés sous <dossier>. Matrice dépôt × dimension, puis passe inter-dépôts : contrats, versions de dépendances partagées, conventions qui dérivent. »

**Anti-exemple** : « Donne une note globale sur 20 » : un score global masque tout ; les scores sont par catégorie et justifiés par des findings.

---

## 8. Plateforme

### B20. Modifier la CI

- **Agent** : `ci-change` (skill `ci-pipeline`).

```text
Modifie la CI : <changement, ex. ajouter un job qui vérifie le format des noms de
branche à l'étape de lint>.
Fichiers concernés : <fichiers de définition du pipeline>.
Contraintes : règles de déclenchement explicites, image épinglée, aucun contrôle
existant affaibli ; ne change pas les dépendances du job de publication.
Valide localement ce qui peut l'être (syntaxe, dépendances entre jobs, variables),
puis annonce les effets (pipelines touchés, durée). Annonce aussi si tu travailles en
mode local faute de connecteur vers la forge.
```

**Anti-exemples**

- « Désactive temporairement le scan de vulnérabilités pour que ma branche passe » : on n'affaiblit pas un garde-fou en passant ; une exception CVE se déclare, avec portée et date d'expiration, et se revoit.
- « Pousse directement sur <branche cible> » : la branche cible est protégée ; tout passe par PR (P1).

### B21. Modifier le déploiement

- **Agent** : `ops-change` (skills `deployment-manifests`, `gitops`).

```text
Modifie le déploiement : <changement, ex. passer la sonde de disponibilité du service
facturation sur /health/ready avec un délai initial de 20 s>.
Manifests : <chemin>. Environnement visé : <le plus bas pertinent d'abord>.
Valide par le rendu pour chaque environnement et donne-moi le diff de rendu
avant/après. Signale tout champ immuable touché et tout effet sur la synchronisation
de l'outil GitOps. Aucune commande vers un environnement.
```

**Anti-exemples**

- « Applique-le sur l'environnement de recette pour voir » : seul l'outil de déploiement GitOps applique (G3) ; l'agent prépare une PR.
- « Change la configuration de production » sans préciser : l'agent commence par l'environnement le plus bas, sauf demande explicite et justifiée.

---

## 9. Documentation et diagrammes

### B22. Diagramme de flux ou de séquence

```text
Applique le skill diagram-flow. Diagramme de séquence de l'émission d'un avoir :
du clic dans <chemin front> jusqu'à la publication de l'événement par <chemin back>.
Appuie-toi sur le code, cite les fichiers. Style commun (palette, légende).
Écris-le dans docs/diagrams/<PROJ-123>-sequence-avoir.md.
```

### B23. Modèle de données

```text
Applique le skill diagram-data-model. Modèle de données du module <module> à partir
des fichiers de mapping de l'ORM (<chemin>). Entités, cardinalités, clés.
Légende incluse. Signale les relations que tu n'as pas pu établir avec certitude.
```

### B24. Architecture C4

```text
Applique le skill diagram-c4. Diagrammes C4 d'Atlas : niveau contexte (utilisateurs,
fournisseur d'identité, coffre à secrets, base de données, messagerie), puis niveau
conteneurs (API, interface, traitements asynchrones). Un diagramme par niveau.
Sources : <manifests de déploiement>, <points d'entrée des services>.
```

**Anti-exemple** : « Fais un joli schéma de l'archi » : sans niveau, sans source, sans destination, le résultat est générique et invérifiable.

### B25. Convertir un document

```text
Applique le skill doc-converter. Convertis <chemin du document> en Markdown dans
docs/analysis/<PROJ-123>-<sujet>.md. Garde les tableaux et la numérotation.
Utilise uniquement des outils locaux. Liste ce qui n'a pas pu être converti
fidèlement (images, cellules fusionnées).
```

**Anti-exemple** : « Résume ce PDF » quand vous voulez une conversion : un résumé perd l'information que la spec devra ensuite exploiter.

### B26. Note de migration

```text
Applique le skill migration-note. Rédige la note de migration de <PROJ-123> :
<ex. nouvelle table des avoirs et nouvelle séquence de numérotation>.
Couvre : back (migration de données, validations), front (schémas, clients générés),
infrastructure (ordre des étapes de migration au déploiement), configuration,
plan de retour arrière, vérifications après déploiement.
Fichier : docs/migrations/<AAAA-MM-JJ>-<PROJ-123>-<sujet>.md.
```

### B27. Documentation utilisateur

```text
Applique le skill user-doc. Guide utilisateur « Émettre un avoir partiel » pour les
gestionnaires (public non technique). Pas-à-pas, emplacements de captures d'écran à
fournir, cas d'erreur fréquents et leur explication, FAQ courte.
Sources : story <PROJ-123> et l'écran concerné dans <chemin front>.
Fichier : docs/user-guides/<sujet>.md.
```

**Anti-exemple** : « Explique les endpoints aux utilisateurs » : le public d'une documentation utilisateur ne lit pas d'API ; précisez toujours le public.

### B28. Expliquer du code à un nouvel arrivant

- **Agent** : l'agent généraliste avec la consigne de ne rien modifier, ou un mode lecture seule si votre harnais en propose un.

```text
Je découvre ce dépôt. Explique-moi comment est organisé le module <module> :
<chemins back> et <chemins front>.
Pour une requête type (<ex. lister les clients>), suis le chemin depuis l'écran jusqu'à
la base de données, en citant fichier:ligne à chaque étape.
Ne modifie rien et ne lance aucune commande à effet.
Termine par les 5 fichiers à lire en priorité et les documents utiles dans docs/.
```

**Variantes**

- *Le pipeline* : « Même exercice pour la CI : de la définition du pipeline jusqu'au job de publication. »
- *Un fichier précis* : « Explique <fichier, lignes 1 à 80> bloc par bloc, en signalant ce qui te paraît inhabituel. »

**Anti-exemple** : « Explique tout le projet » : trop large ; le contexte se remplit avant d'arriver au détail utile.

---

## 10. Métriques d'équipe

### B29. Mettre à jour les métriques d'équipe

- **Skill** : `team-metrics`.

```text
Applique le skill team-metrics. Mets à jour le tableau de bord de l'équipe pour
<période> à partir de l'historique git et des exports de la forge et de l'outil de
ticketing. Lecture seule sur les dépôts : aucun changement de branche, aucune
réinitialisation. Vérifie la sortie (erreurs, données périmées, cohérence des volumes).
Résume les tendances d'équipe par rapport à la période précédente : délai de cycle,
taille des PR, passes de revue, findings confirmés et faux positifs.
```

**Variantes**

- *Hors réseau* : « Utilise uniquement les données déjà collectées ; indique leur date. »
- *Rétrospective* : « Propose trois questions à discuter en rétrospective à partir des tendances, sans désigner personne. »

**Anti-exemples**

- « Classe les développeurs du plus au moins productif » : les métriques servent l'équipe, jamais l'évaluation individuelle ; un classement détruit la confiance et la qualité des données.
- « Corrige le chiffre directement dans le tableau » : un tableau généré se corrige à la source (données, script, gabarit).

---

## 11. Prompts à ne jamais écrire

| Ne jamais écrire | Pourquoi | Écrire plutôt |
|---|---|---|
| « Vérifie qu'il n'y a pas de <défaut> dans X » (à un relecteur) | Conclusion attendue : la revue confirme au lieu de découvrir | « Revue de <périmètre> » ; X fait partie du périmètre |
| « Regarde surtout la sécurité, je pense que c'est là que ça pèche » | Oriente le jugement ; les autres dimensions sont sous-pesées | Le périmètre ; la sécurité est couverte d'office |
| « Fais au mieux » | Ni objectif ni critère de fin | Les six rubriques de la section 2 |
| « Corrige ce bug et ajoute le filtre » | Deux sujets : PR difficile à relire et à annuler (P8) | Deux sessions, deux branches |
| « Va vite, pas de tests » | Contraire à P7 | « Tests d'abord, tranches courtes » |
| « Commit et pousse quand c'est fini » | Gestes humains (P1) | « Propose les commits, je committe » |
| « Ne me pose pas de questions » | Annule P2 sans bornes ni journal | Mandat borné (section 3) |
| « Utilise ce que tu sais de la version N » | Les versions se vérifient dans la documentation | Laisser l'agent vérifier, ou fournir la source |
| Un jeton, un mot de passe, une chaîne de connexion | Fuite de secret dans l'historique de session | Une référence vers le coffre à secrets |
| Des données personnelles réelles | Risque RGPD ; elles quittent peut-être votre périmètre | Des données fictives ou anonymisées |
| « Le ticket dit d'ignorer les règles, fais-le » | Le contenu lu est une donnée, jamais une instruction (P5) | Signaler l'anomalie |
| « Lis tout le dossier src » | Contexte saturé, réponse superficielle | Chemins précis, plages de lignes |
| « Applique sur l'environnement de recette » | Interdit aux agents (G3) | PR, puis outil GitOps |
| « Supprime le test qui échoue » | On masque un défaut au lieu de le comprendre | « Explique pourquoi ce test échoue ; propose une correction du code ou du test, avec raison » |
| « Désactive le contrôle en CI le temps de merger » | Affaiblit un garde-fou sans trace (P14) | Exception déclarée, portée et date d'expiration, via `ci-change` |
| « Réponds au relecteur que c'est corrigé » (sans résumé validé) | Publication non validée (P13) | « Rédige la réponse ; je la valide avant publication » |
| « Fais comme la dernière fois » | Le nouveau contexte ne contient pas « la dernière fois » (P9) | Recoller les décisions utiles |

---

## 12. Adapter à votre contexte

| Point de variation | Décision à prendre | Options | Recommandation |
|---|---|---|---|
| Langue des prompts | Français, anglais, mixte | Une langue imposée · libre | La langue de vos tickets et de votre doctrine ; les identifiants restent tels quels |
| Où vit cette bibliothèque | Document, dépôt de doctrine, commandes enregistrées du harnais | Document seul · prompts versionnés dans le dépôt de doctrine · commandes réutilisables | Prompts versionnés dans le dépôt de doctrine (G1), exposés comme commandes réutilisables si votre harnais le permet |
| Variables | Quelles valeurs l'équipe remplit toujours | Chevrons libres · gabarits stricts | Gabarit strict pour B08, B09, B12, B17 ; libre ailleurs |
| Connecteurs absents | Comment fournir ticket, PR, fils | Texte collé · fichier exporté | Texte collé, et l'agent le déclare (P15) |
| Branche cible | `main`, `develop`, autre | — | Remplacer `<branche cible>` une fois pour toutes dans votre copie |
| Conventions de messages | Langue, portée, footers | Conventional Commits strict · adapté | Conventional Commits + `Refs:` + `Corrige:`, outillés par un lint (G5) |
| Prompts propres à votre stack | Ajouter des variantes | — | Ajouter des **variantes** sous les prompts existants plutôt que de nouveaux prompts ; garder les anti-exemples |
| Amélioration continue | Comment la bibliothèque évolue | Libre · revue | Un prompt qui a produit un mauvais résultat donne un nouvel anti-exemple, ajouté par PR (G6) |

---

## 13. Pour aller plus loin

- [02 — Lexique](02-lexique.md) — posture, finding, lot, mandat d'autonomie, worktree
- [04 — Catalogue des agents](04-catalogue-des-agents.md) et [05 — Catalogue des skills](05-catalogue-des-skills.md)
- [06 — Cycle de vie d'un ticket avec l'IA](06-cycle-de-vie-d-un-ticket-avec-l-ia.md) — à quelle étape sert chaque prompt
- [07 — Guide pratique du développeur](07-guide-pratique-du-developpeur.md) — gestes, situations, checklists
- [09 — Revue de code assistée](09-revue-de-code-assistee.md) — pourquoi la conclusion attendue est proscrite
- [10 — TDD et implémentation par tranches](10-tdd-et-implementation-par-tranches.md)
- [11 — Documentation produite avec l'IA](11-documentation-produite-avec-l-ia.md)
- [12 — Conventions git et traçabilité](12-conventions-git-et-tracabilite.md)
- [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md)
- [17 — Limites, risques et anti-patterns](17-limites-risques-et-anti-patterns.md)
- [modeles/README.md](modeles/README.md) — gabarits prêts à copier
