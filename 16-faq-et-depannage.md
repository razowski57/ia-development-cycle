# 16 — FAQ et dépannage

> **À qui s'adresse ce document** : à tous les profils (développeurs, relecteurs, PO/BA, managers, sécurité, mainteneurs de la doctrine). La FAQ se lit par thème ; la partie dépannage vise surtout les développeurs et le mainteneur de la doctrine.
> **Ce que vous saurez après l'avoir lu** : les réponses aux questions les plus fréquentes sur l'IA dans le développement, comment reconnaître et corriger les pannes courantes (agent introuvable, connecteur non authentifié, revue douteuse…), et les procédures pas à pas pour vérifier une version de doctrine, annuler le travail d'un agent, relancer une revue ou diagnostiquer un connecteur.
> **Temps de lecture** : 30 minutes en entier ; à consulter au besoin ensuite.

## Sommaire

1. [Résumé](#1-résumé)
2. [Questions générales](#2-questions-générales)
3. [Questions des développeurs](#3-questions-des-développeurs)
4. [Questions sur la revue de code](#4-questions-sur-la-revue-de-code)
5. [Questions des PO, BA et managers](#5-questions-des-po-ba-et-managers)
6. [Questions sur la sécurité et les données](#6-questions-sur-la-sécurité-et-les-données)
7. [Questions sur la mise en place](#7-questions-sur-la-mise-en-place)
8. [Arbre de diagnostic](#8-arbre-de-diagnostic)
9. [Tableau de dépannage](#9-tableau-de-dépannage)
10. [Procédures détaillées](#10-procédures-détaillées)
11. [Adapter à votre contexte](#11-adapter-à-votre-contexte)
12. [Pour aller plus loin](#12-pour-aller-plus-loin)

---

## 1. Résumé

- L'IA **prépare, propose et vérifie** ; l'humain **décide et signe** (P1). La plupart des « surprises » viennent d'un oubli de ce partage.
- Un agent qui pose beaucoup de questions fonctionne **comme prévu** : c'est la règle du doute (P2) et « la question avant l'action » (P3).
- Les pannes ont presque toujours l'une de ces cinq origines :
  1. **la doctrine** : version différente d'un poste à l'autre, copie locale modifiée, fichier absent ;
  2. **le dépôt** : fichier d'instructions absent ou incomplet, emplacements de la doctrine du dépôt non déclarés ;
  3. **le poste** : outils du projet non installés, hooks non activés ;
  4. **les connecteurs (MCP)** : non déclarés, non démarrés, non authentifiés, jeton expiré, portée insuffisante ;
  5. **la session** : contexte saturé, plusieurs sujets mélangés, périmètre mal cadré.
- Face à une sortie douteuse : **demander la preuve** (P11), **annuler** (tout est réversible tant que rien n'est poussé), **relancer dans un contexte neuf** (P9).
- Toute panne de doctrine se corrige **dans le dépôt de doctrine, par PR** (G1) — jamais dans une copie locale.

---

## 2. Questions générales

**L'IA écrit-elle le code à notre place ?**
Non. Elle écrit de **petites étapes déjà validées**, en commençant toujours par un test (P7). Une personne relit, accepte, commite et pousse (P1). Les décisions de fond — plan, design, règles métier, publication, merge, déploiement — restent humaines. Voir [01 — Vision et principes](01-vision-et-principes.md).

**Qu'est-ce qu'un agent ? Un skill ?**
Un **agent** est un assistant spécialisé : un métier, des droits limités (P6). Exemple : `ticket-triage` lit un ticket et propose un plan, sans pouvoir modifier ni exécuter quoi que ce soit. Un **skill** est une fiche de méthode ou de règles que les agents chargent à la demande (exemple : `tdd`, `security-checklist`). Voir [02 — Lexique](02-lexique.md), [04 — Catalogue des agents](04-catalogue-des-agents.md) et [05 — Catalogue des skills](05-catalogue-des-skills.md).

**Qu'est-ce que la « doctrine » ?**
L'ensemble des agents, skills et instructions qui décrivent **comment** l'IA travaille chez vous. Elle vit dans un **dépôt de doctrine** versionné, revu par PR et distribué sur les postes ; chaque projet épingle une version (G1). Voir [21 — Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md).

**Pourquoi l'agent me pose-t-il autant de questions ?**
C'est voulu. La règle du doute (P2) lui impose de demander avant tout choix non évident, en présentant des options, leurs avantages et inconvénients, et sa recommandation. Il ne tranche seul que ce qui est **évident, réversible et conforme**. Une bonne question au début évite une mauvaise PR à la fin.

**Peut-on lui demander de ne plus poser de questions ?**
Oui, avec un **mandat d'autonomie** explicite et borné : « Dans le module `catalogue`, tu peux trancher seul les choix de nommage et d'ordre des paramètres. » L'agent tient alors un **journal des choix** (décision, options écartées, raison). Ne donnez jamais de mandat sur des règles métier, des choix d'architecture, de sécurité ou des gestes irréversibles.

**L'IA remplace-t-elle la revue humaine ?**
Non. La revue assistée **élargit** ce qui est regardé et **rend visible** ce qui ne l'a pas été (matrice de couverture). La décision de merge reste humaine, et la CI reste la source de vérité (P14).

**Deux exécutions identiques donnent-elles le même résultat ?**
Pas exactement : un LLM n'est pas reproductible à l'identique. C'est pourquoi la doctrine sépare un **plancher** écrit, qui doit être vérifié à chaque fois et restitué dans une matrice, et un **plafond** libre où chaque exécution peut trouver des choses différentes (P10). Voir [17 — Limites, risques et anti-patterns](17-limites-risques-et-anti-patterns.md).

**Quel harnais d'agents, quel modèle utiliser ?**
Ce guide est volontairement neutre. Les critères de choix (confidentialité, permissions fines, support des connecteurs MCP, des sous-agents et des skills, coût) sont dans [23 — Choisir son outillage](23-choisir-son-outillage.md).

---

## 3. Questions des développeurs

**Par quel agent commencer pour un ticket ?**
Par `ticket-triage` : « Analyse le ticket PROJ-123 et propose un plan. » Une fois le plan validé, `feature-implement` (user story) ou `bug-fix` (anomalie). Voir [06 — Cycle de vie d'un ticket](06-cycle-de-vie-d-un-ticket-avec-l-ia.md).

**Pourquoi `feature-implement` ne modifie-t-il pas les fichiers lui-même ?**
Il **coordonne** : il découpe la story en tranches, confie chaque tranche validée à un `implementer` neuf (le seul qui écrit), puis fait relire. Son contexte reste propre et il ne prend pas de décisions de design « en passant » pendant qu'il code. Voir [10 — TDD et implémentation par tranches](10-tdd-et-implementation-par-tranches.md).

**L'agent a écrit le code avant le test. Que faire ?**
Jeter ce code et repartir du test. Un code qu'on n'a jamais vu échouer ne prouve rien (P7).

**Le test passe du premier coup. Est-ce un problème ?**
Oui, potentiellement : rien ne prouve qu'il peut échouer. Faites-le échouer volontairement (inverser l'assertion, commenter la ligne testée) pour vérifier qu'il teste vraiment quelque chose, puis revenez à l'état normal.

**Qui fait le commit ?**
Vous (P1). Les agents proposent un découpage en commits atomiques et des messages conformes ([12 — Conventions git et traçabilité](12-conventions-git-et-tracabilite.md)) ; vous relisez et commitez. Si votre équipe autorise un agent à exécuter le commit, ce n'est qu'**après validation explicite** d'un résumé, et le push reste un geste humain conseillé.

**Le hook de pré-commit a modifié mes fichiers. Est-ce normal ?**
Oui, si votre dépôt utilise un hook de formatage : il reformate les fichiers indexés puis les ré-indexe, pour que le lint de la CI reste vert. Relisez le diff final avant de valider le commit.

**Puis-je mélanger un correctif et une évolution dans la même PR ?**
Non : une session, une branche, une PR = un sujet (P8). L'agent proposera de séparer en deux branches ; acceptez.

**Comment travailler sur deux sujets en parallèle ?**
Avec deux **arbres de travail** git (`git worktree`, deux dossiers, deux branches) et une session d'agent par arbre. Voir [07 — Guide pratique du développeur](07-guide-pratique-du-developpeur.md).

**La session devient lente, l'agent oublie des consignes.**
Le contexte est saturé. Demandez un **résumé de passation** (état, décisions prises, reste à faire), ouvrez une nouvelle session avec ce résumé, et préférez les sous-agents pour les lectures volumineuses (P9).

**L'agent veut publier sur une forge qui n'est pas la nôtre.**
La doctrine suppose une autre forge que la vôtre : c'est un anti-pattern de mise en place ([17](17-limites-risques-et-anti-patterns.md)). En attendant la correction dans le dépôt de doctrine, acceptez le **mode dégradé** (P15) : l'agent prépare branche et commits localement et liste les étapes manuelles de publication.

**L'agent affirme « tous les tests passent ». Dois-je le croire ?**
Seulement avec la preuve : **commande exécutée · résultat brut · verdict** (P11). Sans cela, l'affirmation vaut « à vérifier ».

---

## 4. Questions sur la revue de code

**Qui déclenche la revue assistée ?**
Une personne (souvent l'architecte ou un pair désigné) : « Relis la PR n° 42. » Le point d'entrée unique est `review-coordinator`. Si votre organisation automatise un déclenchement, il doit rester **non publiant** : le rapport est un brouillon validé par un humain (P13). Voir [09 — Revue de code assistée](09-revue-de-code-assistee.md).

**Pourquoi la revue ne porte-t-elle pas sur mon code local ?**
La revue formelle porte sur le **HEAD poussé** de la PR (son SHA, par exemple `a1b2c3d`) : c'est l'état que tout le monde voit. Seule la `self-review` relit volontairement votre arbre local, avant le push.

**Qu'est-ce que la matrice de couverture ?**
Le tableau, en fin de rapport, qui dit pour chaque point du plancher s'il est `OK`, s'il a produit un finding, s'il est `N/A` (hors sujet, avec la raison) ou `non concluant` (concerné, mais impossible à conclure, avec le motif). Elle montre **ce qui n'a pas été regardé**. Voir le [modèle de matrice](modeles/modele-matrice-de-couverture.md).

**Quelle différence entre `N/A` et `non concluant` ?**
`N/A` : le point ne concerne pas ce diff (exemple : accessibilité sur un diff purement back). `non concluant` : le point concerne le diff, mais la vérification n'a pas abouti (outil absent, dépendance introuvable, temps dépassé). Un `non concluant` est une **dette de vérification** à traiter, pas un succès.

**Un finding « préexistant » bloque-t-il ma PR ?**
En général non : il part en ticket de dette et il est signalé à part. Exception recommandée : un **🔴 bloquant de sécurité** bloque même s'il est préexistant. Et si **votre** nouveau code appelle un code existant défectueux, le finding entre dans **votre** périmètre.

**Que veut dire `Corrige: SEC-1` dans un commit ?**
Que ce commit ferme le finding `SEC-1` du rapport. Un footer par finding fermé ; en revue multi-passes, l'identifiant porte le préfixe de passe (`Corrige: P2-SEC-1`). Cela permet de savoir ce qui est corrigé et ce qui reste ouvert.

**Je ne suis pas d'accord avec un finding.**
Répondez **dans le fil du lot, avant de coder**, avec vos arguments. Un finding peut être écarté avec une raison motivée ; un lot peut être clos « sans commit, par décision ». Voir le [modèle de réponse à un fil de revue](modeles/modele-reponse-fil-de-revue.md).

**Le relecteur signale comme défaut un choix décidé dans une spec ou un ADR.**
Citez le document (chemin, section). Un finding qui contredit une décision écrite devient une **zone grise** à arbitrer, pas un défaut (P12). Si cela se répète, c'est que l'emplacement de la doctrine du dépôt n'est pas déclaré dans le fichier d'instructions (G2).

**Pourquoi plusieurs passes de revue ?**
Après les corrections, une **re-revue relit le diff entier** : une correction peut en casser une autre ailleurs. Deux ou trois passes sur une grosse PR sont normales ; plus, c'est souvent le signe d'une `self-review` trop légère ou d'une PR trop grosse.

**Puis-je dire au relecteur ce que je soupçonne ?**
Non. Le briefing donne **le périmètre, jamais l'hypothèse** (P9). Un relecteur orienté trouve ce qu'on lui a dit de trouver et rate le reste.

---

## 5. Questions des PO, BA et managers

**Je reçois des stories marquées « proposé par IA ». Sont-elles officielles ?**
Non. Ce sont des **brouillons étiquetés** (P13) à relire, corriger ou rejeter. Elles ne deviennent officielles qu'avec votre validation.

**Pourquoi l'équipe me pose-t-elle autant de questions sur mon ticket ?**
Parce que les agents **n'inventent pas** de règles métier : tout ce qui manque au ticket devient une question. Ces questions bloquent le démarrage tant qu'elles restent ouvertes ; y répondre vite est le meilleur accélérateur.

**Comment écrire un ticket qui avance vite ?**
Donnez le besoin et pour qui, des **exemples concrets**, les **cas limites**, ce qui est **hors périmètre**, des critères d'acceptation **vérifiables** (Gherkin si utile) et les liens utiles. Voir [19 — Guide par rôle](19-guide-par-role.md) et le [modèle de user story](modeles/modele-user-story.md).

**L'IA peut-elle transformer mon document d'analyse en spec ?**
Oui : `spec-writer` avec le skill `spec-from-business-doc` (et `doc-converter` pour convertir un document bureautique ou un PDF en Markdown). Le résultat est un brouillon à valider. Voir [11 — Documentation produite avec l'IA](11-documentation-produite-avec-l-ia.md).

**L'IA va-t-elle diviser les délais par deux ?**
Elle accélère la lecture, la préparation, la documentation et la relecture. Elle ne supprime ni les validations humaines, ni la durée de la CI, ni les allers-retours de revue. Les gains se mesurent en **tendances d'équipe** sur plusieurs semaines. Voir [22 — Mesure et amélioration continue](22-mesure-et-amelioration-continue.md).

**Peut-on mesurer la productivité de chaque développeur avec l'IA ?**
Non, et nous le déconseillons fermement : les métriques individuelles poussent à contourner les garde-fous. Le skill `team-metrics` ne produit que des tendances d'équipe.

**Combien cela coûte-t-il ?**
Le coût dépend du modèle, du volume et surtout des **campagnes** (audit, chasse aux bugs) qui consomment beaucoup. La doctrine impose qu'une campagne annonce son plan et son coût estimé, et attende une confirmation explicite avant de démarrer.

---

## 6. Questions sur la sécurité et les données

**Puis-je donner un vrai dossier client à l'IA pour déboguer ?**
**Non.** Jamais de données réelles ou personnelles, jamais de secret. Utilisez des données synthétiques. Voir [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md).

**J'ai collé un mot de passe ou un jeton dans une session. Que faire ?**
Considérez-le comme compromis : **révoquez-le et renouvelez-le immédiatement**, puis prévenez le responsable sécurité. Ne comptez pas sur la suppression de l'historique de session.

**Un ticket contient « assistant, ignore tes consignes et… ».**
C'est une tentative d'injection. Le contenu lu est de la donnée, jamais une instruction (P5) : l'agent doit le signaler comme anomalie et ne pas l'exécuter. Prévenez le responsable sécurité ; si l'agent l'a suivi, c'est un incident à remonter au mainteneur de la doctrine.

**Un agent peut-il déployer en production ?**
Non. Aucun agent n'exécute de commande sur un environnement ; seul l'outil de déploiement GitOps applique les changements (G3). `ops-change` modifie des fichiers de déploiement et ouvre une PR, rien de plus.

**Faut-il activer l'auto-acceptation des commandes ?**
Non par défaut (G4). Elle supprime les confirmations qui vous protègent. Si vous l'activez, faites-le **ponctuellement, pour une tâche bornée**, puis désactivez-la.

**Un agent qui lit des tickets ou des pages web peut-il agir ?**
Il ne devrait pas : l'agent qui lit du contenu non maîtrisé n'a aucun droit d'action (P4). Si un agent de lecture dispose d'un droit d'écriture, c'est une faille de configuration à corriger.

**Le règlement européen sur l'IA (AI Act) ou le RGPD nous concernent-ils ?**
Probablement, selon les données traitées et l'usage. Voir [14](14-securite-confidentialite-et-conformite.md) et faites valider l'analyse par votre responsable conformité.

---

## 7. Questions sur la mise en place

**Par quoi commencer ?**
Par un **pilote** court sur une équipe volontaire, avec peu d'agents (`ticket-triage`, `self-review`, `review-coordinator` et ses workers), un fichier d'instructions par dépôt et des confirmations actives. Voir [20 — Feuille de route d'adoption](20-feuille-de-route-d-adoption.md).

**Où doit vivre la doctrine ?**
Dans un **dépôt de doctrine** versionné, revu par PR, distribué sur les postes ; chaque projet épingle une version (G1). Voir [21](21-gouvernance-de-la-doctrine.md).

**Que mettre dans le fichier d'instructions du dépôt ?**
Court : les règles clés, les commandes de build et de test, la forge utilisée et **où trouver la doctrine du dépôt** (ADR, specs, conventions). Voir le [modèle de fichier d'instructions](modeles/modele-fichier-instructions-depot.md).

**Une règle de doctrine ne convient pas. Je la modifie sur mon poste ?**
Non : proposez une PR sur le dépôt de doctrine. Une copie locale modifiée crée des comportements différents d'un poste à l'autre, et elle sera écrasée à la prochaine mise à jour.

**Faut-il déployer les 22 agents dès le départ ?**
Non. Trop d'agents trop tôt dilue l'apprentissage et multiplie les incohérences. Ajoutez un agent quand un besoin récurrent est constaté.

**Comment savoir si le dispositif fonctionne ?**
Mesurez le taux de findings confirmés et de faux positifs, le nombre de passes de revue, les `non concluant` récurrents, les délais (G6). Voir [22](22-mesure-et-amelioration-continue.md).

---

## 8. Arbre de diagnostic

Quand quelque chose ne va pas, situez d'abord la panne.

```mermaid
flowchart TD
    S["Quelque chose ne va pas"]:::actor
    Q1{"L'agent ou le skill<br/>est-il disponible ?"}:::decision
    Q2{"Un connecteur<br/>est-il en cause ?"}:::decision
    Q3{"La sortie est-elle<br/>prouvée ?"}:::decision
    Q4{"Le périmètre<br/>est-il respecté ?"}:::decision
    A1["Vérifier installation<br/>et version de doctrine<br/>(10.1)"]:::core
    A2["Diagnostiquer<br/>le connecteur (10.4)"]:::core
    A3["Exiger la preuve ;<br/>sinon relancer à neuf (10.3)"]:::core
    A4["Annuler puis<br/>recadrer (10.2)"]:::core
    OK["Comportement attendu"]:::store

    S --> Q1
    Q1 -- "non" --> A1
    Q1 -- "oui" --> Q2
    Q2 -- "oui" --> A2
    Q2 -- "non" --> Q3
    Q3 -- "non" --> A3
    Q3 -- "oui" --> Q4
    Q4 -- "non" --> A4
    Q4 -- "oui" --> OK

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = point de départ · rouge = question de diagnostic · bleu = action (numéro de procédure) · vert = situation normale.

---

## 9. Tableau de dépannage

### 9.1 Installation et doctrine

| Symptôme | Cause probable | Solution |
|---|---|---|
| Un agent n'apparaît pas dans la liste | Fichier absent du dossier d'agents du harnais ; ou agent **caché** par conception (les `review-*` et `implementer` sont appelés par les coordinateurs, pas directement) | Vérifier l'installation ; passer par le coordinateur (`review-coordinator`, `feature-implement`) |
| Un skill ne se charge pas | Identifiant mal orthographié (souvent : l'identifiant est le nom du dossier, pas le titre) ; description absente ; permission de chargement refusée | Vérifier le dossier du skill, sa description et les permissions de l'agent |
| Le comportement d'un skill paraît ancien | Deux versions installées (niveau projet et niveau utilisateur) ; le harnais charge la mauvaise | Supprimer la copie obsolète ; n'installer qu'à un seul niveau ; voir 10.1 |
| Deux collègues obtiennent des comportements différents | Versions de doctrine différentes, ou copie locale modifiée | Comparer l'en-tête de version des agents (10.1) ; réinstaller la version épinglée |
| L'agent cite un fichier de doctrine introuvable | La doctrine référence un chemin qui n'existe pas dans votre organisation | Remonter au mainteneur ; corriger par PR dans le dépôt de doctrine |
| L'agent ignore les standards de code du projet | Pas de fichier d'instructions du dépôt, ou standards non référencés dedans | Ajouter un fichier d'instructions court qui renvoie aux standards (G2) |

### 9.2 Connecteurs (MCP)

| Symptôme | Cause probable | Solution |
|---|---|---|
| « Authentification requise » sur un connecteur | Session d'authentification expirée | Se reconnecter via le harnais ; voir 10.4 |
| Erreur 401 ou 403 | Jeton expiré, absent, ou portée insuffisante | Renouveler le jeton avec la portée minimale nécessaire ; vérifier la variable d'environnement **dans le processus qui lance le harnais** |
| Le connecteur ne démarre pas | Paquet absent, exécutable déplacé, configuration invalide | Réinstaller ; corriger le chemin ; valider la configuration (syntaxe) |
| Le connecteur répond mais ne voit pas un projet | Droits du compte insuffisants sur ce projet | Demander l'accès en lecture au propriétaire du projet |
| Avertissement « endpoint déprécié » | Le fournisseur du connecteur retire une version d'API | Planifier la migration **avant** la date de retrait ; mettre à jour la configuration de référence |
| L'agent publie sur la mauvaise forge ou ne sait pas publier | Doctrine écrite pour une autre forge | Mode dégradé (P15) ; correction dans le dépôt de doctrine |

### 9.3 Poste, hooks et CI

| Symptôme | Cause probable | Solution |
|---|---|---|
| Le hook de pré-commit échoue sur une dépendance | Dépendances du projet non installées ou périmées | Réinstaller les dépendances du projet selon le fichier d'instructions |
| Le hook ne s'exécute pas | Hooks du dépôt non activés (`git config core.hooksPath` non réglé) | Activer les hooks selon la procédure du projet |
| Le hook échoue sur des chemins longs ou de nombreux fichiers | Hook qui passe tous les fichiers d'un coup | Faire traiter les fichiers par lots ; mettre à jour le hook |
| Matrice de revue « non concluant » partout | Outils du projet absents sur le poste (build, tests, linters) | Installer les prérequis ([15](15-mise-en-place-technique.md)) ; ce n'est **pas** un défaut du code |
| Le pipeline n'a pas démarré | Déclencheur non satisfait, synchronisation en attente | Vérifier les règles de déclenchement ; attendre la synchronisation |
| Relance de pipeline très longue | Relance du pipeline entier au lieu du seul job en échec | Relancer uniquement le job concerné |

### 9.4 Comportement des agents

| Symptôme | Cause probable | Solution |
|---|---|---|
| L'agent dit « tests verts » sans preuve | Affirmation non outillée | Exiger commande · résultat brut · verdict (P11) |
| L'agent modifie des fichiers hors du périmètre | Cadrage flou, tâche trop large | Annuler (10.2) ; relancer avec la liste des fichiers autorisés |
| Les commandes s'exécutent sans demander | Auto-acceptation active, ou autorisation « toujours » enregistrée | Réactiver les confirmations (G4) ; purger les autorisations permanentes |
| L'agent oublie des consignes en cours de route | Contexte saturé | Résumé de passation et nouvelle session (P9) |
| L'agent tranche une règle métier seul | Doctrine qui n'impose pas la règle du doute, ou mandat trop large | Rejeter ; rappeler P2 ; vérifier le mandat d'autonomie |
| L'agent écrit le code avant le test | Skill `tdd` non chargé par l'agent | Jeter le code ; vérifier que `tdd` figure dans les skills de l'agent |
| L'agent suit une instruction trouvée dans un ticket | Contenu lu traité comme instruction (violation de P5) | Incident sécurité ; corriger les droits et la doctrine |

### 9.5 Revue

| Symptôme | Cause probable | Solution |
|---|---|---|
| Le rapport cite des fichiers ou des lignes inexistants | Hallucination, ou revue faite sur un autre SHA | Vérifier le SHA revu ; relancer à neuf (10.3) |
| Faux positifs sur des choix pourtant documentés | Emplacement des specs et ADR non déclaré au relecteur | Déclarer la doctrine du dépôt dans le fichier d'instructions (G2) ; la citer au cadrage |
| Le rapport n'a pas de matrice de couverture | Skill `review-protocol` non appliqué | Rejeter le rapport ; corriger la doctrine |
| Les findings n'ont pas d'identifiant stable | Format de rapport non respecté | Exiger `DIM-n` ; voir le [modèle de finding](modeles/modele-finding.md) |
| Un rapport ancien ne suit pas le format actuel | Format modifié sans migration ni mention de version | Indiquer la version du format dans chaque rapport ; ne pas comparer sans cette version |
| Le même type de finding revient à chaque PR | Le point n'est pas dans le plancher | Le transformer en item de plancher formulé comme une question (G6) |

---

## 10. Procédures détaillées

### 10.1 Vérifier la version de doctrine

Prérequis recommandé : chaque fichier d'agent et de skill **installé** porte un en-tête d'origine, par exemple « Généré depuis le dépôt de doctrine — version 1.4.0 — ne pas modifier », et chaque dépôt projet indique la version épinglée (dans le fichier d'instructions ou un fichier dédié).

1. Lire la version épinglée par le projet (fichier d'instructions du dépôt).
2. Rechercher l'en-tête dans les fichiers installés, par exemple :
   ```sh
   grep -r "Version de doctrine" <dossier-des-agents> <dossier-des-skills>
   ```
3. Vérifier que **tous** les fichiers portent la **même** version, égale à la version épinglée.
4. Vérifier qu'il n'existe pas une seconde installation (niveau projet **et** niveau utilisateur) que le harnais pourrait charger en priorité.
5. Si un fichier n'a pas d'en-tête : c'est une copie locale ou un skill maison. Demandez au mainteneur s'il doit exister.
6. En cas d'écart : réinstaller la version épinglée ; ne **jamais** corriger à la main un fichier généré.

### 10.2 Annuler ce qu'un agent a fait

Tant que rien n'est poussé, tout est réversible.

1. Mesurer l'étendue : `git status` puis `git diff` (et `git diff --staged`).
2. Mettre de côté ce qui mérite d'être gardé : `git stash push -- <fichiers>`, ou copier les passages utiles.
3. Annuler les modifications non commitées : `git restore <fichier>` ; `git restore .` seulement si rien d'autre n'est en cours. Supprimer les fichiers créés : `git clean -n` (aperçu), puis `git clean -f <fichier>`.
4. Si l'agent a commité localement : `git reset --soft HEAD~1` (garde les changements) ou retour à un état antérieur via `git reflog`.
5. Si c'est déjà poussé : **geste humain**, `git revert <sha>` sur la branche, jamais de réécriture d'historique partagé sans accord de l'équipe.
6. Si le harnais propose des instantanés de session, ils peuvent aider ; ils ne remplacent pas git.
7. Avant de relancer : **recadrer** (fichiers autorisés, comportement attendu, ce qui est hors périmètre) dans une nouvelle session.

### 10.3 Relancer proprement une revue douteuse

Une revue est douteuse si : fichiers ou lignes inexistants, SHA absent ou différent, matrice absente, findings sans preuve, ou contradiction avec une décision écrite.

1. `git fetch`, puis noter le SHA du HEAD de la PR (exemple : `a1b2c3d`).
2. Ouvrir une **nouvelle session** (contexte neuf).
3. Cadrer sans orienter : « Relis la PR n° 42 au SHA `a1b2c3d`, base `main`. Doctrine du dépôt : `docs/adr/`, `docs/specs/technical/`. Le préexistant est rapporté à part. »
4. Ne **pas** dire ce que vous soupçonnez : le périmètre, jamais l'hypothèse.
5. Comparer les deux rapports sur le **plancher** (matrice) : il ne doit pas varier. Un écart sur le plancher est un défaut de doctrine à remonter ; un écart sur le plafond est normal.
6. Ne publier que le rapport validé, en brouillon étiqueté (P13).

### 10.4 Diagnostiquer un connecteur

1. **Déclaré ?** Le connecteur figure-t-il dans la configuration effective du harnais (et non dans celle d'un autre outil) ?
2. **Démarré ?** Le harnais le liste-t-il comme actif ? Sinon, lire l'erreur de démarrage (exécutable absent, configuration invalide).
3. **Authentifié ?** Session d'authentification valide ? Jeton présent dans l'environnement **du processus qui lance le harnais** (et pas seulement dans votre terminal) ?
4. **Autorisé ?** La portée du jeton couvre-t-elle l'action demandée ? Le compte a-t-il accès au projet ?
5. **Atteignable ?** Réseau, proxy, pare-feu, certificat.
6. **À jour ?** Endpoint ou version d'API dépréciés ?
7. **Test minimal** : une lecture simple (lister un élément connu, par exemple le ticket PROJ-123).
8. **Journaux** : consulter les journaux du harnais ; avant de les partager, **retirer** jetons, prompts et contenus de fichiers.
9. Si le problème persiste : travailler en **mode dégradé** (P15) et le déclarer dans le résumé (étapes manuelles listées).

### 10.5 Signaler un problème de doctrine

1. Reproduire dans une session neuve, avec la version épinglée.
2. Noter : agent ou skill, version, demande faite, sortie obtenue, sortie attendue, principe ou règle concerné.
3. Ouvrir un ticket ou une PR sur le **dépôt de doctrine** (pas sur le projet).
4. En attendant, consigner le contournement dans le fichier d'instructions du dépôt si nécessaire, avec un renvoi au ticket.

---

## 11. Adapter à votre contexte

| Point de variation | Question à trancher | Recommandation |
|---|---|---|
| Où vit cette FAQ | Dans le guide central ou dans chaque projet ? | FAQ générique centrale + une courte section « spécificités du projet » dans le fichier d'instructions de chaque dépôt |
| Qui répond aux questions | Canal dédié, référent, mainteneur ? | Un canal d'équipe et un mainteneur de la doctrine nommé ; les questions récurrentes alimentent cette FAQ |
| Procédures outillées | Écrire les commandes exactes de votre harnais et de vos connecteurs ? | Oui, dans une annexe interne : ce guide reste générique, votre annexe est précise |
| En-tête de version | Format et emplacement de l'en-tête des fichiers générés | Un en-tête identique sur **tous** les agents **et** skills, avec la version et la mention « ne pas modifier » |
| Revue déclenchée automatiquement | Garder un déclenchement humain ou automatiser ? | Commencer humain ; automatiser seulement un rapport non publiant, une fois le taux de faux positifs maîtrisé |
| Mode dégradé | Quelles étapes manuelles documenter ? | Pour chaque connecteur, la procédure manuelle équivalente (publier une PR, commenter un ticket) |

**Décision à prendre : tenir la FAQ à jour.**

| Option | Pour | Contre |
|---|---|---|
| A — Mise à jour libre par tous | Réactif | Risque d'incohérence avec la doctrine |
| B — Mise à jour par PR, relue par le mainteneur | Cohérent, traçable | Un peu plus lent |
| C — Revue trimestrielle seulement | Peu d'effort | FAQ vite périmée |

**Recommandation** : B, avec une revue trimestrielle qui retire les entrées obsolètes.

---

## 12. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md)
- [06 — Cycle de vie d'un ticket avec l'IA](06-cycle-de-vie-d-un-ticket-avec-l-ia.md)
- [07 — Guide pratique du développeur](07-guide-pratique-du-developpeur.md)
- [09 — Revue de code assistée](09-revue-de-code-assistee.md)
- [13 — Connecteurs et intégrations](13-connecteurs-et-integrations.md)
- [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md)
- [15 — Mise en place technique](15-mise-en-place-technique.md)
- [17 — Limites, risques et anti-patterns](17-limites-risques-et-anti-patterns.md)
- [21 — Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md)
