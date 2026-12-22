# 23 — Choisir son outillage

> **À qui s'adresse ce document** : au responsable de la mise en place, aux architectes, à la sécurité, aux achats et au juridique, et au sponsor qui valide la décision.
> **Ce que vous saurez après l'avoir lu** : quelles briques d'outillage choisir, quels critères comptent pour chacune et pourquoi, comment comparer des options avec une matrice pondérée, quelles questions poser aux fournisseurs, et comment éviter de vous enfermer chez l'un d'eux.
> **Temps de lecture** : 30 minutes.

## Sommaire

1. [Résumé](#résumé)
2. [Le principe : la méthode d'abord, l'outil ensuite](#1-le-principe--la-méthode-dabord-loutil-ensuite)
3. [Les briques à choisir](#2-les-briques-à-choisir)
4. [Choisir un harnais d'agents](#3-choisir-un-harnais-dagents)
5. [Choisir les modèles](#4-choisir-les-modèles)
6. [Choisir les connecteurs](#5-choisir-les-connecteurs)
7. [La forge](#6-la-forge)
8. [La CI et les autres outils](#7-la-ci-et-les-autres-outils)
9. [La matrice de critères pondérés](#8-la-matrice-de-critères-pondérés)
10. [Questions à poser aux fournisseurs](#9-questions-à-poser-aux-fournisseurs)
11. [Éviter l'enfermement](#10-éviter-lenfermement)
12. [Le processus de sélection](#11-le-processus-de-sélection)
13. [Adapter à votre contexte](#12-adapter-à-votre-contexte)
14. [Pour aller plus loin](#13-pour-aller-plus-loin)

---

## Résumé

Ce guide ne recommande **aucun produit** : le marché change trop vite et le bon choix dépend de votre contexte. Il fournit une **grille de choix** réutilisable.

- **La méthode avant l'outil** : les principes P1-P15 et G1-G6 disent ce que l'outillage doit permettre. Un outil qui ne permet pas de séparer la lecture de l'action (P4) ou de garder les confirmations de commandes (G4) est disqualifié, quelle que soit sa popularité.
- **Cinq briques** : le **harnais d'agents**, les **modèles**, les **connecteurs (MCP)**, la **forge** et la **CI**.
- **Des critères éliminatoires** (permissions par agent, confirmations, conformité des données) et des **critères pondérés** (qualité mesurée par vos évaluations, coût, ergonomie…).
- **Une preuve de concept** de 2 à 3 semaines, mesurée avec vos propres jeux d'évaluation, vaut mieux que toutes les démonstrations commerciales.
- **Restez portable** : doctrine en Markdown, sources neutres projetées vers chaque harnais, connecteurs au standard MCP, plan de réversibilité écrit.

> **La phrase à retenir :** *choisissez l'outil qui applique votre méthode, pas la méthode que permet votre outil.*

---

## 1. Le principe : la méthode d'abord, l'outil ensuite

Chaque principe du dispositif se traduit en **exigence d'outillage** :

| Principe | Exigence pour l'outillage |
|---|---|
| P1 — L'humain garde les gestes irréversibles | Pouvoir interdire à un agent de commiter, pousser, publier, fusionner ; confirmations obligatoires |
| P4 — Séparer la lecture de l'action | Permissions **par agent** : un agent de lecture sans écriture, sans exécution, sans délégation |
| P5 — Le contenu lu est de la donnée | Connecteurs en lecture seule disponibles ; pas d'exécution automatique de contenu lu |
| P6 — Un agent = un métier, droits minimaux | Définition d'agents distincts avec droits distincts |
| P9 — Contexte frais | Sous-agents lancés dans un contexte neuf, avec un briefing contrôlé |
| P10 — Plancher écrit | Chargement de skills (méthodes, checklists) à la demande |
| P11 — Prouver | Exécution de commandes (build, tests) avec confirmation, sortie brute accessible |
| P14 — La CI est la source de vérité | Statuts de CI visibles depuis la PR |
| P15 — Mode dégradé | Fonctionnement local quand un connecteur est indisponible |
| G1 — Doctrine versionnée et distribuée | Configuration (agents, skills, instructions) lisible depuis des fichiers versionnables |
| G2 — Fichier d'instructions du dépôt | Chargement automatique d'un fichier d'instructions à la racine du dépôt |
| G3 — La production n'est jamais touchée par un agent | Pouvoir interdire certaines commandes ; pas d'identifiants de production sur les postes |
| G4 — Confirmations actives par défaut | Mode « demander » par défaut ; auto-acceptation désactivable par politique |

---

## 2. Les briques à choisir

```mermaid
flowchart LR
    DEV(["Développeur"]):::actor
    H["Harnais d'agents<br/>agents, skills,<br/>permissions"]:::tech
    M["Modèles<br/>LLM"]:::tech
    C["Connecteurs MCP"]:::tech
    DOC[("Dépôt de doctrine")]:::store
    REPO[("Dépôt du projet<br/>fichier d'instructions")]:::store
    F["Forge<br/>PR, fils de revue"]:::core
    T["Outil de ticketing"]:::core
    W["Wiki / base<br/>documentaire"]:::core
    CI["CI<br/>source de vérité"]:::core

    DEV --> H
    H --> M
    H --> C
    DOC -->|"projection"| H
    REPO --> H
    C --> F
    C --> T
    C --> W
    F --> CI

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
```

**Légende** : jaune = humain · violet = briques propres au dispositif d'IA · vert = sources versionnées · bleu = outils de développement existants.

| Brique | Rôle | Souvent déjà en place ? |
|---|---|---|
| **Harnais d'agents** | Exécute les agents, charge les skills, applique les permissions, lance les sous-agents | Non |
| **Modèles** | Raisonnent et produisent le texte et le code | Non |
| **Connecteurs (MCP)** | Donnent accès à la forge, au ticketing, au wiki, à la documentation | Non |
| **Forge** | PR, fils de revue, protection de branches | Oui |
| **CI** | Build, tests, analyses, gates | Oui |
| **Outil de ticketing**, **wiki / base documentaire** | Sources et destinations des brouillons | Oui |

En général, on **garde** la forge, la CI et le ticketing existants, et on **vérifie** qu'ils offrent ce dont le dispositif a besoin (§6 et §7). Le vrai choix porte sur le harnais, les modèles et les connecteurs.

---

## 3. Choisir un harnais d'agents

### 3.1 Les critères

Importance : **É** = éliminatoire · **I** = important · **C** = confort.

| Critère | Pourquoi (principe) | Comment le tester | Importance |
|---|---|---|---|
| **Agents définis par fichier** (mission, droits, délégations) | P6, G1 | Créer un agent depuis un fichier Markdown versionné | É |
| **Permissions fines par agent** : écriture, exécution de commandes, délégation, accès aux connecteurs | P4, P6 | Un agent de lecture ne peut ni écrire, ni exécuter, ni déléguer, **même si on le lui demande** | É |
| **Confirmations de commandes** avec mode « demander » par défaut, et possibilité d'interdire l'auto-acceptation par politique | G4, P1 | Vérifier qu'une commande demande confirmation ; tenter de désactiver la confirmation globalement | É |
| **Sous-agents** dans un contexte neuf, avec liste blanche des agents délégables | P9 | Un coordinateur lance trois relecteurs ; chacun ne voit que son briefing | É |
| **Skills chargés à la demande** (description visible, corps chargé au besoin) | P10, économie de contexte | Vérifier que seul le skill nécessaire est chargé | I |
| **Fichier d'instructions du dépôt** chargé automatiquement | G2 | Un fichier à la racine est pris en compte sans configuration | I |
| **Connecteurs MCP** locaux et distants, avec droits par agent | P4, P5 | Brancher un connecteur en lecture seule à un seul agent | I |
| **Instantanés et annulation** des modifications de fichiers | Réversibilité, P15 | Annuler les modifications d'une tranche | I |
| **Journalisation** des actions (commandes, fichiers modifiés, connecteurs appelés), exportable | Audit, sécurité, mesure | Retrouver après coup ce qu'un agent a exécuté | I (É en secteur régulé) |
| **Multi-modèles** : choisir le modèle par agent | Coût, qualité (§4.3) | Affecter un modèle rapide au triage, un modèle fort à la revue sécurité | I |
| **Configuration versionnable par projet** | G1 | La configuration vit dans le dépôt, sans secret | I |
| **Gestion des secrets** hors des fichiers de configuration (variables d'environnement, coffre à secrets) | Sécurité | Aucun jeton en clair dans un fichier versionné | É |
| **Politique centrale** (administration : modèles autorisés, connecteurs autorisés, interdictions) | Gouvernance | Imposer une interdiction à tous les postes | I (É en grand groupe) |
| **Mode non interactif** (lancer un agent depuis un script ou la CI) | Évaluations, campagnes | Exécuter un jeu d'évaluation sans intervention | I |
| **Exécution locale ou cloud** | Données, réseau | Voir §3.2 | Selon contexte |
| **Format ouvert** des agents et skills (Markdown, en-têtes lisibles) | Portabilité (§10) | Relire les fichiers sans l'outil | I |
| **Ergonomie** : interface, intégration à l'éditeur, terminal | Adoption | Avis de l'équipe pilote | C |
| **Systèmes d'exploitation** supportés | Parc existant | Installer sur chaque type de poste | É si un OS est exclu |
| **Maturité** : stabilité, fréquence des changements cassants, documentation, communauté | Coût de maintenance de la doctrine | Historique des versions, notes de migration | I |

### 3.2 Décision à prendre : exécution locale ou cloud

| Option | Pour | Contre |
|---|---|---|
| **A — Harnais sur le poste du développeur** | Accès direct au dépôt local, aux tests, aux outils ; contrôle des commandes ; fonctionne avec des modèles distants ou locaux | Configuration de chaque poste ; dépend de la puissance et de l'environnement du poste |
| **B — Agents exécutés dans un environnement cloud isolé** (bac à sable) | Environnement reproductible, isolé du poste ; parallélisme | Le code part dans un environnement tiers ; moins de contrôle interactif ; coût d'infrastructure |
| **C — Mixte** : interactif en local, campagnes et évaluations dans un environnement isolé | Le meilleur des deux | Deux environnements à maintenir |

**Recommandation** : **A** pour le travail quotidien (contrôle humain, P1, G4), **C** à partir du niveau 4 pour les campagnes et les évaluations.

---

## 4. Choisir les modèles

### 4.1 Les critères

| Critère | Pourquoi | Comment le mesurer | Importance |
|---|---|---|---|
| **Qualité de raisonnement sur votre code** | Précision des findings, justesse des plans | **Vos** jeux d'évaluation (voir [22](22-mesure-et-amelioration-continue.md#6-évaluer-les-agents)), pas les classements publics | É |
| **Fiabilité de l'appel d'outils** | Les agents lancent des commandes, lisent des fichiers, appellent des connecteurs | Taux d'appels réussis dans les évaluations | É |
| **Respect des consignes** | Règle du doute, gestes réservés, format des rapports | Cas d'évaluation P1, P2, P5 | É |
| **Fenêtre de contexte** | Taille des diffs, specs et rapports traitables | Cas sur un gros diff ; qualité en fin de contexte | I |
| **Coût** | Soutenabilité | Coût par cas d'évaluation et par activité | I |
| **Latence** | Confort, temps de campagne | Temps moyen par cas | C à I |
| **Hébergement et localisation des données** | Conformité, clauses clients | Contrat, documentation du fournisseur | É selon contexte |
| **Rétention et non-entraînement** | Confidentialité du code | Engagement contractuel écrit | É |
| **Conformité** : RGPD, règlement européen sur l'IA, certifications (par exemple ISO 27001) | Obligations légales et clients | Documents du fournisseur, audit | É selon contexte |
| **Stabilité des versions** (pouvoir épingler une version de modèle) | Reproductibilité des évaluations, G1 | Le fournisseur permet-il de fixer une version ? Préavis avant retrait ? | I |
| **Disponibilité et limites de débit** | Campagnes, travail en équipe | Engagements de service | I |

### 4.2 Décision à prendre : mode d'hébergement

| Option | Pour | Contre |
|---|---|---|
| **A — API d'un fournisseur de modèles** | Modèles les plus récents ; aucune infrastructure | Données hors de votre périmètre ; dépendance ; conditions contractuelles à négocier |
| **B — Modèle fourni, hébergé dans votre environnement cloud** | Données dans votre périmètre contractuel ; localisation maîtrisée | Choix de modèles parfois plus restreint ; coût ; délai de disponibilité des nouveautés |
| **C — Modèle à poids ouverts auto-hébergé** | Contrôle total ; aucune donnée ne sort | Infrastructure (calcul spécialisé) coûteuse ; qualité souvent inférieure sur les tâches complexes ; exploitation à votre charge |
| **D — Mixte** selon la sensibilité | Adapté à chaque usage | Complexité ; doctrine à évaluer sur plusieurs modèles |

**Recommandation** : décidez selon votre **classification des données**. Pour la plupart des entreprises, **A ou B avec engagement contractuel de non-rétention et de non-entraînement** ; **C ou D** quand des contraintes réglementaires ou contractuelles interdisent toute sortie de données.

### 4.3 Affecter un modèle par type d'agent

| Type d'agent | Besoin dominant | Profil de modèle suggéré |
|---|---|---|
| Coordinateurs (`review-coordinator`, `feature-implement`, campagnes) | Raisonnement, planification, consolidation | Modèle le plus fort |
| `review-security`, `review-architecture`, `review-integration` | Raisonnement fin, peu de faux positifs | Modèle fort |
| `implementer`, `bug-fix` | Code correct, appel d'outils fiable | Modèle fort ou intermédiaire |
| `review-back`, `review-front`, `review-tests` | Application d'un plancher | Intermédiaire, à valider par évaluation |
| `ticket-triage`, `story-writer`, `doc-converter` | Lecture, synthèse | Rapide et économique |

> Validez chaque affectation par vos évaluations : un modèle plus économique qui fait baisser la précision des findings coûte plus cher en relecture humaine qu'il ne fait gagner.

---

## 5. Choisir les connecteurs

Les connecteurs (MCP, *Model Context Protocol*, standard ouvert) donnent aux agents l'accès à la forge, au ticketing, au wiki ou à une documentation technique.

| Critère | Pourquoi | Importance |
|---|---|---|
| **Lecture seule possible**, séparée de l'écriture | P4 : l'agent qui lit un ticket n'a aucun droit d'action | É |
| **Granularité des droits** (par outil du connecteur, par agent) | P6 | É |
| **Authentification** à portée réduite (jetons limités à un projet, durée courte, délégation de l'utilisateur) | Limiter l'impact d'une fuite | É |
| **Secrets hors des fichiers** de configuration | Sécurité | É |
| **Journalisation** des appels | Audit | I |
| **Maintenance** : éditeur ou communauté actifs, versions, préavis de dépréciation | Un connecteur retiré coupe un flux | I |
| **Local ou distant** | Réseau, données | Selon contexte |
| **Comportement en cas d'indisponibilité** | P15 : l'agent doit pouvoir travailler en mode dégradé | I |
| **Provenance vérifiée** (source connue, intégrité) | Un connecteur est du code exécuté avec vos droits | É |

Règles :

- Un **connecteur d'écriture** (publier un commentaire, créer un ticket) n'est donné qu'aux agents qui en ont besoin, et chaque écriture passe par un **accord humain** (P1, P13).
- Surveillez les **dépréciations** : notez dans le registre de doctrine la date de fin de chaque version de connecteur utilisée.
- Plus de détails dans [13 — Connecteurs et intégrations](13-connecteurs-et-integrations.md).

---

## 6. La forge

| Exigence | Pourquoi | Si absent |
|---|---|---|
| **Fils de revue résolvables** (un fil par sujet, statut résolu / non résolu) | Un post par lot de correction, traitable séparément ; suivi finding ↔ correction | Publication d'un rapport unique ; suivi manuel des lots |
| **API** pour lire une PR, ses fichiers, ses fils, et y publier | Connecteurs de revue | Mode dégradé : préparation locale, publication manuelle (P15) |
| **Gabarits de PR** | G5 : description homogène, case self-review | Gabarit diffusé hors forge, plus fragile |
| **Protection de branches** (approbation humaine, CI verte, fils résolus) | P1, P14 | Bloquant : à mettre en place avant le pilote |
| **Statuts de CI visibles dans la PR** | P14 : l'agent et l'humain voient le verdict | Les agents doivent aller chercher le résultat ailleurs ; risque de l'ignorer |
| **Étiquettes de PR** | Mesure (PR assistées, passes) | Convention dans le titre |
| **PR en brouillon** | P13 : préparer sans publier | Branche sans PR jusqu'à validation |
| **Historique des événements** (dates d'ouverture, de revue, de fusion) | Délais (voir [22](22-mesure-et-amelioration-continue.md)) | Collecte manuelle |

---

## 7. La CI et les autres outils

### 7.1 La CI

| Exigence | Pourquoi |
|---|---|
| **Reproductible en local** (mêmes commandes) | P11 : l'agent prouve localement avant la PR ; `ci-change` valide localement |
| **Rapides** : retour en moins de 30 minutes idéalement | Boucle courte ; sans cela, les agents et les humains contournent la CI |
| **Rapports lisibles par machine** (tests, couverture, analyse statique de qualité, scanner de vulnérabilités (CVE)) | Les agents de revue lisent les résultats au lieu de les deviner |
| **Gates** : lint des messages de commit, format, tests, analyses | G5 |
| **Contrôle de la doctrine épinglée** | G1 : détecter une copie locale éditée |
| **Secrets gérés** dans un coffre à secrets | Sécurité |
| **Possibilité de lancer un agent** en CI (optionnel, non publiant) | Évaluations, self-review automatique au niveau 4 |

> **Décision à prendre : lancer des agents en CI ?** Utile pour les évaluations de la doctrine et, plus tard, pour une self-review non publiante. Contreparties : secrets d'accès aux modèles dans la CI, coût, bruit, et risque d'éloigner l'humain de la décision. **Recommandation** : non au démarrage ; oui pour les évaluations du dépôt de doctrine ; self-review non publiante seulement au niveau 4, après évaluation.

### 7.2 Outil de ticketing et wiki / base documentaire

| Exigence | Pourquoi |
|---|---|
| Étiquettes personnalisables (`ia-finding`, `ia-finding/confirme`…) | Mesure (voir [22](22-mesure-et-amelioration-continue.md#3-comment-collecter)) |
| Statut « brouillon » ou équivalent | P13 : ce que publie l'IA est un brouillon |
| API ou connecteur, avec lecture seule possible | P4 |
| Champs structurés (critères d'acceptation, type) | Qualité de l'entrée des agents |

---

## 8. La matrice de critères pondérés

### 8.1 Méthode

1. **Lister les critères** (sections 3 à 7), en séparant **éliminatoires** et **pondérés**.
2. **Vérifier les éliminatoires** : une option qui en échoue un seul est écartée, quel que soit son score.
3. **Pondérer** chaque critère de 1 (accessoire) à 5 (essentiel), **avant** de voir les options, pour éviter de pondérer en faveur de son favori.
4. **Noter** chaque option de 0 à 4 : 0 = absent · 1 = insuffisant · 2 = acceptable · 3 = bon · 4 = excellent. Les notes de qualité viennent **des évaluations** de la preuve de concept.
5. **Calculer** le score pondéré : somme de (poids × note), rapportée au maximum possible.
6. **Analyser la sensibilité** : le classement change-t-il si l'on modifie un poids de ±1 ? Si oui, la décision est serrée : documentez-le.
7. **Écrire une ADR** avec la matrice, la décision et les raisons.

### 8.2 Gabarit à remplir

**Critères éliminatoires**

| Critère éliminatoire | Option A | Option B | Option C |
|---|---|---|---|
| Permissions par agent (lecture sans écriture ni exécution) | ☐ | ☐ | ☐ |
| Confirmations de commandes actives par défaut, non désactivables par politique | ☐ | ☐ | ☐ |
| Sous-agents en contexte neuf | ☐ | ☐ | ☐ |
| Secrets hors des fichiers de configuration | ☐ | ☐ | ☐ |
| Engagement de non-rétention et de non-entraînement | ☐ | ☐ | ☐ |
| Localisation des données conforme | ☐ | ☐ | ☐ |
| Systèmes d'exploitation du parc supportés | ☐ | ☐ | ☐ |

**Critères pondérés**

| Critère | Poids (1-5) | Option A (0-4) | Option B (0-4) | Option C (0-4) |
|---|---|---|---|---|
| Qualité mesurée par les évaluations (précision, rappel) | | | | |
| Fiabilité de l'appel d'outils | | | | |
| Respect des consignes (P1, P2, P5) | | | | |
| Skills à la demande | | | | |
| Fichier d'instructions du dépôt | | | | |
| Connecteurs MCP et droits par agent | | | | |
| Journalisation exportable | | | | |
| Multi-modèles | | | | |
| Instantanés et annulation | | | | |
| Configuration versionnable par projet | | | | |
| Politique centrale | | | | |
| Mode non interactif | | | | |
| Format ouvert et portabilité | | | | |
| Coût total estimé | | | | |
| Latence | | | | |
| Ergonomie (avis de l'équipe pilote) | | | | |
| Maturité et stabilité | | | | |
| **Score pondéré (% du maximum)** | | | | |

### 8.3 Exemple fil rouge (options anonymisées, notes fictives)

Exemplia compare trois combinaisons harnais + modèles après une preuve de concept de trois semaines sur le module catalogue d'Atlas. Les trois options passent tous les critères éliminatoires, sauf l'option C qui ne permet pas d'empêcher l'auto-acceptation des commandes par politique : elle est **écartée**.

| Critère | Poids | Option A | Option B |
|---|---|---|---|
| Qualité mesurée par les évaluations | 5 | 3 | 4 |
| Fiabilité de l'appel d'outils | 4 | 3 | 4 |
| Respect des consignes | 5 | 4 | 3 |
| Skills à la demande | 3 | 4 | 2 |
| Fichier d'instructions du dépôt | 4 | 4 | 3 |
| Connecteurs MCP et droits par agent | 4 | 3 | 3 |
| Journalisation exportable | 3 | 2 | 4 |
| Multi-modèles | 3 | 4 | 1 |
| Configuration versionnable par projet | 4 | 4 | 2 |
| Format ouvert et portabilité | 4 | 4 | 2 |
| Coût total estimé | 4 | 3 | 2 |
| Ergonomie | 2 | 3 | 4 |
| **Score pondéré** | | **155 / 180 = 86 %** | **128 / 180 = 71 %** |

Lecture : l'option B obtient une meilleure qualité brute (+5 points pondérés) et une meilleure journalisation, mais l'option A respecte mieux les consignes et est plus portable, multi-modèles et versionnable. Analyse de sensibilité : aucune variation de ±1 sur un poids n'inverse le classement ; l'écart (27 points) est robuste. Point de vigilance noté : la journalisation de l'option A est faible, à compléter par un export des journaux. **Décision** : option A, avec une clause de réévaluation dans un an (ADR-012 d'Exemplia).

---

## 9. Questions à poser aux fournisseurs

### 9.1 Données et confidentialité

- [ ] Où les données envoyées (code, tickets, prompts) sont-elles traitées et stockées ? Dans quels pays ?
- [ ] Combien de temps sont-elles conservées ? Peut-on obtenir une rétention nulle ?
- [ ] Sont-elles utilisées pour entraîner ou améliorer des modèles ? L'engagement est-il contractuel ?
- [ ] Qui, chez le fournisseur et ses sous-traitants, peut y accéder, et dans quels cas ?
- [ ] Comment exercer les droits prévus par le RGPD ? Un accord de traitement des données est-il fourni ?
- [ ] Quelle est la liste des sous-traitants ? Comment êtes-vous informés de ses changements ?

### 9.2 Sécurité

- [ ] Quelles certifications (par exemple ISO 27001) et quels rapports d'audit pouvez-vous communiquer ?
- [ ] Comment sont gérés les secrets et l'authentification (jetons à portée réduite, authentification unique) ?
- [ ] Quelles protections contre l'injection de prompt sont prévues côté outil ?
- [ ] Comment les incidents de sécurité sont-ils notifiés, et dans quel délai ?
- [ ] Les actions des agents sont-elles journalisées ? Les journaux sont-ils exportables ?

### 9.3 Technique

- [ ] Peut-on définir des permissions par agent (écriture, exécution, délégation, connecteurs) ?
- [ ] Peut-on imposer des politiques centrales (interdire l'auto-acceptation, restreindre les modèles et connecteurs) ?
- [ ] Les agents, skills et instructions sont-ils des fichiers lisibles et versionnables ?
- [ ] Le standard MCP est-il supporté, en local et à distance ?
- [ ] Peut-on épingler une version de modèle ? Quel préavis avant son retrait ?
- [ ] Peut-on exécuter les agents sans interaction (scripts, CI) ?
- [ ] Quelle est la politique de changements cassants et de dépréciation ?

### 9.4 Coûts

- [ ] Quel est le modèle de prix (siège, usage, forfait) ? Comment évolue-t-il ?
- [ ] Peut-on fixer des plafonds de consommation par équipe, avec alertes ?
- [ ] Les rapports de consommation sont-ils détaillés par activité ou par projet ?

### 9.5 Conformité et réversibilité

- [ ] Comment le fournisseur se positionne-t-il vis-à-vis du règlement européen sur l'IA ?
- [ ] Quelles garanties sur la propriété intellectuelle du code produit ?
- [ ] En cas d'arrêt du contrat : quelles données récupère-t-on, sous quel format, dans quel délai ? Leur suppression est-elle attestée ?
- [ ] Que devient la configuration (agents, skills) si l'on change d'outil ?

---

## 10. Éviter l'enfermement

### 10.1 Les mécanismes

| Mécanisme | Ce qu'il protège | Mise en œuvre |
|---|---|---|
| **Doctrine portable en Markdown** | Votre principal investissement : la méthode | Agents et skills en Markdown avec des en-têtes simples ; aucun format binaire ni propriétaire |
| **Sources neutres + projections** | La possibilité d'utiliser plusieurs harnais | La doctrine source ne cite aucun outil propre à un harnais ; un générateur produit les fichiers au format de chaque harnais (voir [21](21-gouvernance-de-la-doctrine.md#36-distribution-et-épinglage)) |
| **Noms d'outils abstraits** dans les skills | Les procédures | Écrire « l'outil de lecture des fils de revue » ; la correspondance est faite dans la projection |
| **Connecteurs au standard MCP** | Les intégrations | Préférer les connecteurs standard aux intégrations propriétaires |
| **Fichier d'instructions du dépôt au format courant** (`AGENTS.md`) | La configuration de chaque projet | Un fichier Markdown à la racine, lu par la plupart des harnais |
| **Évaluations indépendantes de l'outil** | La capacité à comparer | Jeux de cas exécutables avec n'importe quel harnais |
| **Multi-modèles** | La dépendance à un fournisseur de modèles | Doctrine évaluée sur au moins deux modèles |
| **Données exportables** | La mesure et l'audit | Journaux et rapports dans des formats ouverts, archivés chez vous |
| **Plan de réversibilité écrit** | La continuité | Procédure de bascule, testée une fois par an |

```mermaid
flowchart LR
    SRC[("Doctrine source<br/>Markdown neutre")]:::store
    GEN["Générateur<br/>de projections"]:::tech
    HA["Harnais A<br/>format A"]:::core
    HB["Harnais B<br/>format B"]:::core
    HC["Harnais futur<br/>format C"]:::core
    EV["Jeux d'évaluation<br/>communs"]:::tech
    D{"Résultats<br/>équivalents ?"}:::decision

    SRC --> GEN
    GEN --> HA
    GEN --> HB
    GEN -.->|"nouvelle projection"| HC
    HA --> EV
    HB --> EV
    EV --> D

    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : vert = source unique · violet = outillage de la doctrine · bleu = harnais cibles · rouge = vérification par les évaluations. Ajouter un harnais revient à écrire une nouvelle projection, puis à vérifier les résultats avec les mêmes évaluations.

### 10.2 Test de portabilité annuel

Une fois par an :

1. Projeter la doctrine vers un second harnais (ou un second modèle).
2. Exécuter le jeu d'évaluation complet.
3. Noter les écarts et le temps nécessaire à la bascule.
4. Mettre à jour le plan de réversibilité.

Ce test coûte quelques jours ; il transforme une dépendance subie en choix maîtrisé.

---

## 11. Le processus de sélection

| Étape | Durée indicative | Livrable |
|---|---|---|
| 1. Exigences | 1 semaine | Liste des critères éliminatoires et pondérés, poids validés (avant de voir les options) |
| 2. Présélection | 1 à 2 semaines | 2 à 4 options qui passent les éliminatoires sur documentation |
| 3. Questions aux fournisseurs | En parallèle | Réponses écrites (§9), analyse du juridique et de la sécurité |
| 4. Preuve de concept | 2 à 3 semaines | Chaque option testée sur un dépôt d'exercice et sur un dépôt réel non sensible, avec le même jeu d'évaluation et 2 à 3 développeurs |
| 5. Matrice et sensibilité | 2 à 3 jours | Matrice remplie, analyse de sensibilité |
| 6. Décision | 1 réunion | ADR signée par le sponsor ; décision de doctrine si l'outillage change la projection |
| 7. Contrat | Variable | Clauses de données, de réversibilité et de prix validées |

> Ne laissez pas une démonstration commerciale remplacer la preuve de concept : seul votre code, vos conventions et vos jeux d'évaluation disent ce que l'outil vaut **chez vous**.

---

## 12. Adapter à votre contexte

| Contexte | Ce qui change |
|---|---|
| **Startup / petite structure** | Processus de sélection court (2 à 3 semaines), preuve de concept sur le vrai dépôt ; privilégier un outil sans infrastructure ; garder la doctrine en Markdown neutre dès le premier jour, même avec un seul harnais. |
| **Grand groupe** | Politique centrale (administration, modèles et connecteurs autorisés) éliminatoire ; achats et juridique associés dès l'étape 1 ; plusieurs harnais tolérés si la doctrine est projetée ; catalogue de connecteurs validés. |
| **Secteur régulé** | Localisation et rétention éliminatoires ; journalisation exhaustive éliminatoire ; préférence pour l'hébergement dans votre périmètre (options B, C ou D du §4.2) ; évaluation de la conformité au règlement européen sur l'IA ; plan de réversibilité exigé. |
| **Sous-traitance** | L'outillage doit être compatible avec la politique de **chaque client** : configurations séparées, éventuellement modèles différents par client ; aucune donnée d'un client dans un contexte partagé ; acceptation écrite de l'outillage par le client. |
| **Accès réseau restreint** | Connecteurs locaux, modèles hébergés en interne ; mode dégradé (P15) comme fonctionnement normal pour certains flux. |

Décisions à prendre et à documenter dans une ADR :

| Décision | Options | Recommandation par défaut |
|---|---|---|
| Nombre de harnais | Un seul / plusieurs tolérés | Un seul au départ, doctrine projetable dès le départ |
| Hébergement des modèles | API / cloud de l'entreprise / auto-hébergé / mixte | Selon la classification des données (§4.2) |
| Un modèle ou plusieurs | Un pour tout / par type d'agent | Par type d'agent, validé par évaluation |
| Exécution | Locale / cloud isolé / mixte | Locale pour l'interactif, isolée pour les campagnes |
| Agents en CI | Non / évaluations seulement / self-review non publiante | Évaluations seulement au départ |
| Fréquence de réévaluation | Annuelle / à chaque renouvellement de contrat | Annuelle, avec test de portabilité |

---

## 13. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md) : les principes qui fondent les exigences d'outillage.
- [03 — Architecture de référence](03-architecture-de-reference.md) : comment les briques s'assemblent.
- [13 — Connecteurs et intégrations](13-connecteurs-et-integrations.md) : connecteurs MCP en détail.
- [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md) : exigences de données et de sécurité.
- [15 — Mise en place technique](15-mise-en-place-technique.md) : installation de l'outillage choisi.
- [20 — Feuille de route d'adoption](20-feuille-de-route-d-adoption.md) : place du choix d'outillage dans la phase de cadrage.
- [21 — Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md) : projections et épinglage.
- [22 — Mesure et amélioration continue](22-mesure-et-amelioration-continue.md) : construire les jeux d'évaluation utilisés pour comparer les options.
- [24 — Méthodologies de référence](24-methodologies-de-reference.md) : choisir une méthode avant de choisir un outil, et les combiner.
- Modèles : [ADR](modeles/modele-adr.md), [charte d'usage](modeles/modele-charte-usage-ia.md).
