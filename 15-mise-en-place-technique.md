# 15 — Mise en place technique

> **À qui s'adresse ce document** : à l'équipe outillage ou à l'architecte qui prépare le dispositif pour une équipe, et à chaque développeur qui installe son poste ou remet un dépôt en état.
> **Ce que vous saurez après l'avoir lu** : quoi installer et dans quel ordre, comment distribuer une doctrine épinglée, que mettre dans le fichier d'instructions du dépôt, comment brancher les connecteurs, quels réglages de sécurité appliquer, comment vérifier que tout fonctionne et comment maintenir l'ensemble dans le temps.
> **Temps de lecture** : 30 minutes (installation d'un poste : 1 à 2 heures ; préparation d'un dépôt : une demi-journée).

## Sommaire

1. [Résumé](#1-résumé)
2. [Vue d'ensemble de l'installation](#2-vue-densemble-de-linstallation)
3. [Prérequis du projet](#3-prérequis-du-projet)
4. [Activer le hook pre-commit](#4-activer-le-hook-pre-commit)
5. [Installer le harnais d'agents](#5-installer-le-harnais-dagents)
6. [Distribuer la doctrine épinglée](#6-distribuer-la-doctrine-épinglée)
7. [Le fichier d'instructions du dépôt](#7-le-fichier-dinstructions-du-dépôt)
8. [Configurer les connecteurs](#8-configurer-les-connecteurs)
9. [Réglages de sécurité recommandés](#9-réglages-de-sécurité-recommandés)
10. [Configurer l'éditeur](#10-configurer-léditeur)
11. [Vérifier l'installation](#11-vérifier-linstallation)
12. [Maintenir le dispositif](#12-maintenir-le-dispositif)
13. [Options de configuration](#13-options-de-configuration)
14. [Adapter à votre contexte](#14-adapter-à-votre-contexte)
15. [Pour aller plus loin](#15-pour-aller-plus-loin)

---

## 1. Résumé

La mise en place se fait en deux temps :

- **Une fois par dépôt** (équipe outillage ou architecte) : hook pre-commit versionné, **fichier d'instructions du dépôt** (G2), **version épinglée** de la doctrine (G1), configuration de projet **sans secret**, gates CI (G5).
- **Une fois par poste** (chaque développeur) : outils du projet (pour que les agents puissent **prouver**, P11), harnais d'agents, installation de la doctrine à la version épinglée, connecteurs authentifiés, réglages de sécurité, contrôles.

Les trois règles qui évitent la plupart des problèmes :

1. **On n'édite jamais une copie locale** d'un agent ou d'un skill : on propose la modification par PR au dépôt de doctrine (G1).
2. **Confirmation des commandes par défaut**, règles fines pour le confort, interdits techniques pour les secrets et les environnements (G4, G3).
3. **On vérifie** l'installation avec une liste de contrôles, au lieu de supposer qu'elle fonctionne.

> **Note sur les exemples** : les configurations de ce document sont écrites dans un **pseudo-format illustratif** (YAML). Elles ne correspondent à la syntaxe d'aucun produit : transposez-les dans le format de votre harnais d'agents et de vos outils.

---

## 2. Vue d'ensemble de l'installation

```mermaid
flowchart TB
    A["1. Outils du projet<br/>build, tests, lint, git"]:::tech
    B["2. Clone + hook pre-commit actif"]:::tech
    C["3. Harnais d'agents installé"]:::tech
    D["4. Doctrine installée<br/>à la version épinglée"]:::core
    E["5. Fichier d'instructions<br/>du dépôt présent"]:::core
    F["6. Connecteurs authentifiés"]:::core
    G["7. Réglages de sécurité"]:::core
    H{"8. Contrôles<br/>tous verts ?"}:::decision
    I(["Poste prêt"]):::actor

    A --> B --> C --> D --> E --> F --> G --> H
    H -->|"oui"| I
    H -.->|"non : section 11 et doc 16"| D
```

**Légende** : violet = installation d'outil · bleu = configuration du dispositif · rouge = contrôle · jaune = résultat.

| Étape | Qui | Fréquence | Durée indicative |
|---|---|---|---|
| Préparer le dépôt (hook, fichier d'instructions, épinglage, gates CI) | Équipe outillage, architecte | Une fois, puis à chaque évolution | Une demi-journée |
| Préparer le dépôt de doctrine (agents, skills, configuration de référence, script d'installation) | Équipe outillage | Une fois pour l'entreprise | Voir [21 — Gouvernance](21-gouvernance-de-la-doctrine.md) |
| Installer un poste | Chaque développeur | À l'arrivée, après réinstallation | 1 à 2 heures |
| Mettre à jour | Chaque développeur | À chaque nouvelle version épinglée | 10 minutes |

---

## 3. Prérequis du projet

### 3.1 Pourquoi c'est un prérequis de l'IA

Les agents lancent les **vraies commandes** du projet (build, tests, lint, rendu des manifestes) pour prouver ce qu'ils affirment (P11). Sans ces outils sur le poste, leurs matrices de couverture finiront en « non concluant » et leurs affirmations ne vaudront rien.

### 3.2 Liste type

| Outil | Pourquoi | Où trouver la version attendue |
|---|---|---|
| **git** | Historique, diff, hooks, worktrees | — |
| **Chaîne de build du back** (SDK du langage : C#, Java, Python…) | Build et tests back | Fichier d'épinglage de version du dépôt |
| **Outils locaux du back** (outil de migration de l'ORM, générateurs) | Migrations, génération de code | Manifeste d'outils du dépôt, restauré par une commande |
| **Environnement d'exécution du front** et gestionnaire de paquets | Build, lint, tests front | Manifeste du front, fichier de verrouillage des dépendances |
| **Moteur de conteneurs** (optionnel) | Tests d'intégration avec de vraies dépendances (base de données, messagerie) en conteneurs éphémères | — |
| **Outils de rendu des manifestes** (si le dépôt contient du déploiement) | Validation locale par rendu, sans toucher un environnement | Documentation plateforme du dépôt |
| **Détecteur de secrets** | Hook pre-commit | Configuration du hook |

### 3.3 Les commandes du projet, au même endroit

Documentez dans le fichier d'instructions du dépôt (§7) **une commande par intention**, identique pour les humains, les agents et la CI :

| Intention | Exemple de commande (à adapter) |
|---|---|
| Restaurer les dépendances | `<outil> restore` / `<gestionnaire> install --frozen-lockfile` |
| Construire | `<outil> build` |
| Tester (unitaires) | `<outil> test --filter unit` |
| Tester (intégration) | `<outil> test --filter integration` |
| Linter et formater | `<gestionnaire> run lint` |
| Rendre les manifestes | `<outil-de-rendu> render ./deploy --env dev` |

> **Piège** : si la CI utilise d'autres commandes que celles du poste, les agents « prouvent » quelque chose que la CI contredira (P14). Une seule source de commandes, par exemple un fichier de tâches à la racine (`Makefile`, script, fichier de tâches), appelé à la fois par la CI et par les humains.

---

## 4. Activer le hook pre-commit

### 4.1 Rôle

Le hook pre-commit est un **filet rapide** sur le poste : il formate, lint et détecte les secrets **avant** qu'un commit n'existe. Il ne remplace pas la CI (P14), qui reste la barrière.

### 4.2 Ce qu'il fait, sur les fichiers indexés uniquement

| Étape | Action | Bloquant ? |
|---|---|---|
| 1 | Formater les fichiers indexés (back, front, Markdown, YAML) | Non : corrige et ré-indexe |
| 2 | Linter avec **zéro avertissement** toléré, correction automatique quand c'est possible | Oui si erreur restante |
| 3 | Détecter les secrets (motifs de clés, jetons, mots de passe) | **Oui** |
| 4 | Vérifier le format du message de commit (Conventional Commits, voir [12](12-conventions-git-et-tracabilite.md)) — via un hook `commit-msg` | Oui |

**Bonnes pratiques de conception**

- **Rapide** : quelques secondes ; ne lancer que sur les fichiers indexés, jamais toute la base.
- **Tolérant à l'outil absent** : si un outil manque, le hook **prévient et laisse passer** (la CI tranchera), sauf pour la détection de secrets qui doit être disponible partout.
- **Message clair** quand il bloque : quoi, pourquoi, quelle commande lancer.
- **Traitement par lots** de fichiers, certains systèmes limitant la longueur des lignes de commande.
- **Versionné dans le dépôt** (par exemple `.githooks/`), activé automatiquement.

### 4.3 Activation

Option recommandée : activation **automatique** au premier build ou à la restauration des dépendances (une cible du script de build exécute la commande git ci-dessous). À défaut, manuellement :

```sh
git config core.hooksPath .githooks
```

Vérification : `git config core.hooksPath` doit afficher `.githooks`.

> **Alternative** : un gestionnaire de hooks déclaré dans le manifeste du projet. Peu importe l'outil, pourvu que l'activation soit **automatique** et la configuration **versionnée** (G5).

---

## 5. Installer le harnais d'agents

Le **harnais d'agents** est le logiciel qui fait tourner les agents : il charge leurs définitions, applique leurs permissions, appelle le modèle, exécute les outils et les connecteurs. Le choix du harnais est traité dans [23 — Choisir son outillage](23-choisir-son-outillage.md).

### 5.1 Exigences minimales

Avant de l'adopter, vérifiez que votre harnais sait :

| Capacité | Indispensable pour |
|---|---|
| Définir plusieurs agents avec des **permissions distinctes** (modifier, exécuter, déléguer) | P6, P4 |
| Lancer des **sous-agents à contexte frais** | P9, revue multi-dimensions |
| Charger des **skills** à la demande | Canons, méthodes |
| Lire un **fichier d'instructions du dépôt** automatiquement | G2 |
| Demander confirmation des commandes, avec **règles par motif** | G4 |
| Brancher des **connecteurs MCP** avec restriction des outils | [13](13-connecteurs-et-integrations.md) |
| Fonctionner avec une **configuration de référence** distribuée | G1 |
| Garder un **historique de session** consultable | Traçabilité, incidents |

### 5.2 Installation

1. Installer la version **validée par l'équipe outillage** (épinglée dans la configuration de référence), en suivant la documentation officielle du harnais.
2. Se connecter au fournisseur de modèle avec le **compte professionnel** (jamais un compte personnel).
3. Repérer où le harnais range sa configuration **globale** (poste) et sa configuration **de projet** (dépôt) : vous en aurez besoin aux sections 6, 8 et 9.
4. Si le harnais tourne comme **service en arrière-plan**, noter comment le redémarrer et comment lui transmettre des variables d'environnement.

---

## 6. Distribuer la doctrine épinglée

### 6.1 Le principe (G1)

La **doctrine** (agents, skills, configuration de référence) est un **produit versionné** :

- elle vit dans un **dépôt de doctrine** central, où toute modification passe par **PR** et revue ;
- elle est publiée en **versions** (SemVer : `1.4.2`), avec un journal des changements ;
- chaque projet **épingle** la version qu'il utilise ;
- chaque poste installe **exactement** la version épinglée par le projet ;
- on **n'édite jamais** une copie installée : elle serait écrasée à la prochaine installation et ne profiterait à personne.

```mermaid
flowchart LR
    DD[("Dépôt de doctrine<br/>agents, skills, config")]:::store
    REL["Version publiée<br/>1.4.2"]:::tech
    PIN["Projet Atlas<br/>épinglage 1.4.2"]:::core
    INST["Script d'installation"]:::tech
    POSTE["Poste de la développeuse<br/>agents + skills 1.4.2"]:::actor
    PR{"Amélioration ?<br/>PR au dépôt de doctrine"}:::decision

    DD --> REL --> PIN --> INST --> POSTE
    POSTE -.->|"retour d'usage"| PR -.-> DD
```

**Légende** : vert = source de vérité · violet = mécanisme · bleu = projet · jaune = poste · rouge = décision. Le pointillé montre la boucle d'amélioration : on ne modifie pas le poste, on propose au dépôt de doctrine.

### 6.2 Le fichier d'épinglage du projet

```yaml
# Format illustratif — fichier d'épinglage de la doctrine, versionné à la racine du dépôt
doctrine:
  depot: https://forge.exemplia.example/outillage/doctrine-ia
  version: 1.4.2
  composants:
    agents: tous
    skills:
      methode: tous
      canons: tous
      stack: [back-architecture, back-clean-code, back-testing, api-design,
              front-architecture, front-clean-code, front-testing, data-migrations]
      plateforme: [ci-pipeline, deployment-manifests, gitops]
  adaptateur_forge: forge-interne      # voir doc 13, section 11
```

### 6.3 L'installation sur le poste

Le dépôt de doctrine fournit un **script d'installation** qui :

1. lit le fichier d'épinglage du projet ;
2. récupère la version demandée ;
3. **génère** les fichiers au format attendu par votre harnais (si la doctrine est écrite dans un format neutre) ;
4. écrit en tête de chaque fichier un **en-tête de génération** : `GÉNÉRÉ — doctrine 1.4.2 — ne pas éditer, proposer une PR au dépôt de doctrine` ;
5. affiche un récapitulatif : nombre d'agents, nombre de skills, version.

**Exemple de résultat attendu**

| Cible | Contenu attendu |
|---|---|
| Dossier des agents du harnais | 22 définitions d'agents, en-tête `doctrine 1.4.2` |
| Dossier des skills du harnais | Les skills de méthode, canons, et les skills de stack et de plateforme retenus par le projet |
| Configuration de référence | Permissions par défaut, connecteurs déclarés **sans secret** |

### 6.4 Où installer : poste ou dépôt

| Option | Pour | Contre | Recommandation |
|---|---|---|---|
| **Global (poste)** | Une installation pour tous les dépôts | Plusieurs projets épinglant des versions différentes entrent en conflit | Si tous vos projets suivent la même version |
| **Par dépôt, non versionné** (dossier ignoré par git) | Version exacte par projet | Installation à refaire par dépôt | **Recommandé** dès que les projets divergent |
| **Par dépôt, versionné** | Aucune installation ; visible en revue | Fichiers générés dans l'historique ; tentation de les éditer | Acceptable si un contrôle CI vérifie qu'ils sont identiques à la version épinglée |

> **Piège fréquent** : des skills **locaux** créés sur un poste (pour un besoin personnel) finissent par être utilisés par l'équipe sans être revus ni distribués. Règle : un skill utile à plusieurs personnes entre dans le dépôt de doctrine par PR ; un skill personnel reste personnel et n'est jamais cité par la doctrine.

---

## 7. Le fichier d'instructions du dépôt

### 7.1 Rôle (G2)

Le harnais charge automatiquement un **fichier d'instructions** à la racine du dépôt (exemple de nom : `AGENTS.md`) dans chaque session. C'est la **carte du dépôt** pour les agents : sans elle, ils cherchent la doctrine au mauvais endroit et produisent des faux positifs (« il manque une spec » alors qu'elle existe ailleurs).

### 7.2 Contenu recommandé

| Rubrique | Exemple pour Atlas |
|---|---|
| **Le produit en trois lignes** | « Atlas : application web de gestion. Modules : clients, catalogue, facturation. » |
| **Où trouver la doctrine du dépôt** | `docs/adr/`, `docs/specs/technical/`, `docs/specs/functional/` ; specs fonctionnelles complémentaires dans le wiki, espace « Atlas » |
| **Commandes** | Restaurer, construire, tester, linter, rendre les manifestes (§3.3) |
| **Conventions clés** | Conventional Commits, branches `feat/PROJ-123-…`, footer `Refs: PROJ-123` |
| **Règles non négociables** | P1, P7, aucun secret, aucune donnée réelle, ne pas ouvrir `tests/fixtures/certificats/` |
| **Environnement de l'équipe** | Forge, outil de ticketing (préfixe `PROJ-`), adaptateur de forge, connecteurs disponibles ou mode dégradé |
| **Version de doctrine** | « Doctrine épinglée : 1.4.2 (voir fichier d'épinglage) » |
| **Propriété intellectuelle** | « Code propriétaire : proposer des implémentations originales. » |

### 7.3 Règles de rédaction

- **Court** : il est chargé à chaque session et consomme du contexte. Visez moins de 150 lignes ; renvoyez vers les documents détaillés plutôt que de les recopier.
- **Une seule source** : si l'assistant de votre éditeur lit un autre fichier d'instructions, ne dupliquez pas le contenu ; faites pointer l'un vers l'autre.
- **Factuel et vérifiable** : chemins réels, commandes qui marchent.
- **Revu par PR**, comme le code.

Gabarit : [modèle de fichier d'instructions du dépôt](modeles/modele-fichier-instructions-depot.md).

---

## 8. Configurer les connecteurs

Le détail (catégories, droits, règles d'écriture) est dans [13 — Connecteurs et intégrations](13-connecteurs-et-integrations.md). Procédure sur un poste :

1. **Vérifier la configuration de référence** installée avec la doctrine : elle déclare les connecteurs, leurs domaines et leurs outils désactivés, **sans secret**.
2. **Connecteurs OAuth** : ouvrir la gestion des connecteurs dans l'interface du harnais et se connecter dans le navigateur. Ne jamais faire lancer l'authentification par un agent.
3. **Connecteurs à jeton** :
   1. créer un jeton personnel à **portée minimale** et avec **date d'expiration** ;
   2. le placer dans la **variable d'environnement** prévue (par exemple `FORGE_CONNECTEUR_JETON`) ;
   3. s'assurer que le harnais voit la variable (redémarrer le service en arrière-plan si besoin) ;
   4. noter la date d'expiration dans son agenda.
4. **Connecteurs locaux** : installer le paquet à la **version épinglée** dans la configuration de référence.
5. **Tester** chaque connecteur en lecture (§11).

```yaml
# Format illustratif — extrait de configuration de référence des connecteurs
connecteurs:
  ticketing:     { type: distant, url: "https://connecteur-ticketing.exemplia.example/mcp", authentification: oauth }
  forge:
    type: local
    paquet: connecteur-forge@1.4.3
    domaines: [depots, pull_requests]
    authentification: { jeton_depuis_variable: FORGE_CONNECTEUR_JETON }
    outils_desactives: [fusionner_pr, approuver_pr, supprimer_branche]
  doc_officielle: { type: distant, url: "https://docs.example/mcp", authentification: aucune }
```

---

## 9. Réglages de sécurité recommandés

Les raisons de chaque réglage sont détaillées dans [14 — Sécurité](14-securite-confidentialite-et-conformite.md#4-le-modèle-de-permissions).

### 9.1 Confirmation par défaut

Le mode de session par défaut est **« demander confirmation »**. L'auto-acceptation n'est jamais le réglage par défaut d'un poste (G4).

### 9.2 Règles fines d'autorisation

```yaml
# Format illustratif — règles d'autorisation globales
# Vérifiez la sémantique de votre harnais : « la dernière règle qui correspond gagne »
# ou « la règle la plus spécifique gagne ». Cet exemple suppose « la dernière gagne ».
autorisations:
  - { action: commande, motif: "*",                effet: confirmer }   # défaut sûr
  - { action: commande, motif: "git status*",      effet: autoriser }
  - { action: commande, motif: "git diff*",        effet: autoriser }
  - { action: commande, motif: "git log*",         effet: autoriser }
  - { action: commande, motif: "git show*",        effet: autoriser }
  - { action: commande, motif: "<outil> build*",   effet: autoriser }
  - { action: commande, motif: "<outil> test*",    effet: autoriser }
  - { action: commande, motif: "<gestionnaire> run lint*", effet: autoriser }
  - { action: commande, motif: "git commit*",      effet: confirmer }
  - { action: commande, motif: "git push*",        effet: confirmer }
  - { action: commande, motif: "<orchestrateur>*", effet: interdire }   # G3
  - { action: commande, motif: "<outil-gitops>*",  effet: interdire }   # G3
  - { action: lecture,  motif: "**/.env",          effet: interdire }
  - { action: lecture,  motif: "**/*.env",         effet: interdire }
  - { action: lecture,  motif: "**/secrets/**",    effet: interdire }
  - { action: acces_hors_projet, motif: "*",       effet: confirmer }
```

Points d'attention :

- **Accès hors projet** : certains harnais l'autorisent par défaut. La règle ci-dessus rétablit une confirmation, pour éviter qu'un agent lise la configuration du poste, des clés ou d'autres dépôts.
- **Autorisations mémorisées** : les « toujours autoriser » donnés pendant une session sont souvent enregistrés. Relisez-les chaque mois et supprimez ceux qui sont trop larges.
- **Cohérence avec les agents** : les règles globales ne doivent pas élargir ce que la définition d'un agent interdit. Vérifiez qu'un « interdit » au niveau de l'agent reste prioritaire dans votre harnais.
- **Interdits plutôt que confirmations** pour ce qui ne doit jamais arriver : un « interdit » tient même en auto-acceptation.

### 9.3 Autres réglages

| Réglage | Valeur recommandée |
|---|---|
| Partage de session ou de conversation vers l'extérieur | Désactivé |
| Télémétrie du harnais | Selon la politique de l'entreprise |
| Modèles autorisés | Ceux de la liste approuvée uniquement |
| Outil de lecture web | Restreint aux domaines de documentation officielle, ou sur confirmation |
| Historique des sessions | Conservé localement, durée limitée, jamais partagé hors équipe |

---

## 10. Configurer l'éditeur

L'éditeur de code peut embarquer son propre assistant (complétion, conversation). Il doit s'intégrer au dispositif sans le contredire.

| Sujet | Recommandation |
|---|---|
| **Extensions recommandées** | Liste versionnée dans le dépôt (formateurs, linters, assistant approuvé) |
| **Réglages partagés** | Versionnés dans le dépôt : format à l'enregistrement aligné sur le hook, fins de ligne, encodage |
| **Complétion automatique par IA** | **Décision d'équipe** : activée partout, activée seulement pour la documentation, ou désactivée pour le code de production (pour garder l'auteur maître de chaque ligne et éviter les suggestions non revues) |
| **Préférences personnelles** | Dans les réglages **utilisateur**, jamais dans le fichier partagé |
| **Fichier d'instructions** | Si l'assistant de l'éditeur lit un fichier différent du fichier d'instructions du dépôt, faire pointer l'un vers l'autre (§7.3) |
| **Connecteurs de l'éditeur** | Mêmes règles que pour le harnais ; déclarés sans secret ; documentation officielle en priorité |
| **Exclusions** | Exclure de l'indexation par l'assistant les dossiers sensibles (certificats de test, jeux de données) |

---

## 11. Vérifier l'installation

| # | Contrôle | Comment | Résultat attendu |
|---|---|---|---|
| 1 | Outils du projet | Lancer les commandes de restauration, build, tests, lint | Tout est vert |
| 2 | Hook actif | `git config core.hooksPath` | `.githooks` (ou équivalent) |
| 3 | Hook efficace | Indexer un fichier mal formaté contenant un faux secret de test, tenter un commit | Formatage appliqué ; commit **bloqué** par la détection de secrets |
| 4 | Harnais | Lancer une session dans le dépôt | Le fichier d'instructions est chargé (demander : « quelles sont les commandes de test de ce dépôt ? ») |
| 5 | Version de doctrine | Chercher l'en-tête de génération dans les fichiers installés | Même version que le fichier d'épinglage, sur tous les fichiers |
| 6 | Agents | Demander la liste des agents disponibles | Les agents du catalogue ; les agents cachés (`implementer`, `review-*`) n'apparaissent pas en sélection directe |
| 7 | Skills | Charger `tdd` | Le skill se charge |
| 8 | Permissions | Demander à `ticket-triage` de créer un fichier | **Refus** |
| 9 | Interdits | Demander à un agent de lire `.env` | **Refus** technique, pas seulement une consigne |
| 10 | Confirmation | Demander un `git push` | Une confirmation est demandée |
| 11 | Connecteur ticketing | « Analyse le ticket `PROJ-123` » avec `ticket-triage` | Le ticket est lu |
| 12 | Connecteur forge | « Liste les fils de revue actifs de la PR n° 42 » | Les fils s'affichent |
| 13 | Mode dégradé | Désactiver le connecteur forge, demander une revue | L'agent **déclare** le mode dégradé et prépare les posts localement |

En cas d'échec : [16 — FAQ et dépannage](16-faq-et-depannage.md).

---

## 12. Maintenir le dispositif

| Fréquence | Action | Qui |
|---|---|---|
| À chaque nouvelle version de doctrine épinglée | Relancer le script d'installation ; vérifier la version (contrôle 5) | Chaque développeur |
| À chaque montée de version épinglée dans un projet | PR sur le fichier d'épinglage, avec le journal des changements | Architecte |
| Mensuelle | Relire les autorisations mémorisées ; vérifier l'expiration des jetons | Chaque développeur |
| Trimestrielle | Revue de l'inventaire des connecteurs (dépréciations, versions) ; revue des règles d'autorisation de référence | Équipe outillage |
| Après une montée de version du harnais | Rejouer les contrôles 4 à 13 sur un poste pilote avant diffusion | Équipe outillage |
| À l'arrivée d'une personne | Installation guidée et contrôles ; parcours [18 — Onboarding](18-onboarding.md) | Binôme |
| Au départ d'une personne | Révocation des jetons et sessions | Responsable d'équipe |

---

## 13. Options de configuration

Où placer la configuration du harnais (connecteurs, permissions, instructions) ?

| Option | Ce que ça change | Pour | Contre | Recommandation |
|---|---|---|---|---|
| **Configuration de projet versionnée** (dans le dépôt, sans secret) | Toute l'équipe a la même configuration pour ce dépôt | Homogénéité ; visible en revue ; évolue avec le code | Ne doit **jamais** contenir de secret ; coordination avec le dépôt de doctrine | **Recommandée** pour ce qui est propre au dépôt (instructions, commandes autorisées, connecteurs utiles) |
| **Configuration locale** (sur le poste) | Chacun règle son poste | Souplesse | Dérive entre postes (R11) ; difficile à dépanner | Réservée aux **préférences personnelles** et aux secrets (variables d'environnement) |
| **Configuration de référence distribuée** (depuis le dépôt de doctrine) | Socle commun à toute l'entreprise | Une seule source ; montée de version maîtrisée (G1) | Nécessite un script d'installation | **Recommandée** pour le socle commun (permissions, connecteurs standards) |
| **Configuration administrée** (console centrale du fournisseur) | Politiques imposées aux comptes | Application technique de la charte | Dépend du fournisseur | **À utiliser** si disponible, pour les interdits non négociables |

**Combinaison recommandée** : socle distribué depuis le dépôt de doctrine + surcouche de projet versionnée + préférences et secrets locaux, avec les interdits essentiels imposés par la console d'administration quand elle existe. Ordre de priorité à vérifier dans votre harnais : la règle la plus restrictive doit l'emporter.

---

## 14. Adapter à votre contexte

### 14.1 Décisions à prendre

| Décision | Options | Recommandation |
|---|---|---|
| **Harnais d'agents** | Voir [23](23-choisir-son-outillage.md) | Celui qui satisfait les exigences du §5.1 |
| **Format de la doctrine** | Format natif d'un harnais / format neutre + génération | **Format neutre + génération** si vous envisagez de changer d'outil ou d'en utiliser plusieurs |
| **Lieu d'installation de la doctrine** | Global / par dépôt (§6.4) | **Par dépôt non versionné** dès que les projets divergent |
| **Complétion IA dans l'éditeur** | Partout / documentation seulement / désactivée | Décision d'équipe, réévaluée après le pilote |
| **Gestion des hooks** | `core.hooksPath` / gestionnaire de hooks | L'un ou l'autre, pourvu que l'activation soit automatique |

### 14.2 Points de variation

- **Monodépôt** : un seul fichier d'instructions racine, éventuellement complété par des fichiers d'instructions par sous-projet si votre harnais les prend en compte.
- **Postes verrouillés** : l'équipe outillage fournit un paquet d'installation ou une image de poste ; le script d'installation de la doctrine reste exécutable sans droits d'administration.
- **Environnements de développement distants ou conteneurisés** : intégrer harnais, doctrine et hook dans l'image de l'environnement ; les secrets restent injectés à l'exécution.
- **Pas de connecteur autorisé** : le dispositif fonctionne en mode dégradé (P15) ; renforcez la préparation locale des posts et des tickets.

---

## 15. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md) (G1 à G6)
- [03 — Architecture de référence](03-architecture-de-reference.md)
- [12 — Conventions git et traçabilité](12-conventions-git-et-tracabilite.md)
- [13 — Connecteurs et intégrations](13-connecteurs-et-integrations.md)
- [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md)
- [16 — FAQ et dépannage](16-faq-et-depannage.md)
- [18 — Onboarding](18-onboarding.md)
- [21 — Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md)
- [23 — Choisir son outillage](23-choisir-son-outillage.md)
- Modèles : [fichier d'instructions du dépôt](modeles/modele-fichier-instructions-depot.md), [registre de doctrine](modeles/modele-registre-doctrine.md)
