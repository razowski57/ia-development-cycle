# 19 — Guide par rôle

> **À qui s'adresse ce document** : à chaque profil d'une équipe qui adopte l'IA dans son développement — PO/BA, développeur, architecte, architecte-DevOps, testeur/QA, chef de projet/manager, responsable sécurité/conformité, sponsor/direction, mainteneur de la doctrine.
> **Ce que vous saurez après l'avoir lu** : pour votre rôle, ce que les agents font pour vous, ce que vous décidez, ce qu'on attend de vous, les agents à connaître et les pièges à éviter ; et, pour l'équipe, qui intervient à quelle étape.
> **Temps de lecture** : 5 à 10 minutes pour votre rôle ; 30 minutes en entier.

## Sommaire

1. [Résumé](#1-résumé)
2. [Qui intervient à quelle étape](#2-qui-intervient-à-quelle-étape)
3. [PO et BA](#3-po-et-ba)
4. [Développeur](#4-développeur)
5. [Architecte](#5-architecte)
6. [Architecte-DevOps](#6-architecte-devops)
7. [Testeur et QA](#7-testeur-et-qa)
8. [Chef de projet et manager](#8-chef-de-projet-et-manager)
9. [Responsable sécurité et conformité](#9-responsable-sécurité-et-conformité)
10. [Sponsor et direction](#10-sponsor-et-direction)
11. [Mainteneur de la doctrine](#11-mainteneur-de-la-doctrine)
12. [Tableau rôle par agent](#12-tableau-rôle-par-agent)
13. [Adapter à votre contexte](#13-adapter-à-votre-contexte)
14. [Pour aller plus loin](#14-pour-aller-plus-loin)

---

## 1. Résumé

- Pour **tous** les rôles, la règle est la même : les agents **préparent, proposent, vérifient** ; les humains **décident et signent** (P1, P13).
- Chaque rôle garde ses décisions : le **métier** pour la PO, le **plan et le code** pour le développeur, le **go de publication** des revues pour l'architecte, la **plateforme** pour l'architecte-DevOps, la **recette** pour le testeur, les **arbitrages et moyens** pour le manager et le sponsor, la **doctrine** pour son mainteneur.
- Ce qui change surtout : il faut **expliciter** ce qu'on savait implicitement (règles métier, emplacement des specs, conventions), parce qu'un agent n'invente pas — il demande (P2).
- Le piège commun à tous les rôles : la **sur-confiance**. Un rapport bien rédigé n'est pas une preuve (P11).

---

## 2. Qui intervient à quelle étape

```mermaid
flowchart LR
    C["Cadrage<br/>story-writer, spec-writer,<br/>brainstorm"]:::core
    T["Préparation<br/>ticket-triage"]:::core
    I["Implémentation<br/>feature-implement, bug-fix"]:::core
    R["Revue<br/>self-review,<br/>review-coordinator"]:::core
    D["Déploiement<br/>outil GitOps"]:::tech
    PO(["PO / BA<br/>valide stories et règles"]):::actor
    DEV(["Développeur<br/>valide plan, commite"]):::actor
    ARC(["Architecte<br/>go de publication"]):::actor
    QA(["Testeur<br/>recette"]):::actor
    G{"Merge<br/>humain"}:::decision

    C --> T --> I --> R --> G --> D
    PO -.-> C
    DEV -.-> T
    DEV -.-> I
    ARC -.-> R
    QA -.-> D

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : bleu = étape outillée par des agents · jaune = rôle humain qui valide · rouge = décision humaine irréversible · violet = déploiement, appliqué uniquement par l'outil GitOps (G3).

| Étape | Agents | Responsable de la décision | Consulté |
|---|---|---|---|
| Cadrage | `story-writer`, `spec-writer`, `brainstorm` | PO / BA | Architecte, développeur, QA |
| Préparation | `ticket-triage` | Développeur (plan) | PO (questions métier), architecte |
| Implémentation | `feature-implement`, `bug-fix`, `implementer` | Développeur (tranches, commits) | Architecte si choix de design |
| Revue avant PR | `self-review` | Développeur | — |
| Revue formelle | `review-coordinator` et ses workers | Architecte ou relecteur désigné (publication, lots) | Développeur |
| Correction | `review-fix` | Développeur | Relecteur |
| Merge | aucun | Relecteur humain, CI verte (P14) | — |
| Plateforme | `ci-change`, `ops-change` | Architecte-DevOps | Architecte, sécurité |
| Campagnes | `bug-hunter`, `repo-audit`, `portfolio-audit` | Architecte (lancement, coût) | Manager |

---

## 3. PO et BA

**Ce que les agents font pour vous**
- `story-writer` découpe un besoin en **user stories INVEST** : titre, « En tant que… je veux… afin de… », critères d'acceptation testables (Gherkin si utile), hors périmètre, dépendances, et les **questions** qu'il vous pose. Voir le [modèle de user story](modeles/modele-user-story.md).
- `spec-writer` transforme votre document d'analyse en **spécification technico-fonctionnelle** (skill `spec-from-business-doc`, avec `doc-converter` pour convertir un document bureautique ou un PDF).
- `brainstorm` structure un choix ouvert : options contrastées (MVP rapide, maîtrise du risque, coût d'exploitation), tableau, recommandation.
- `ticket-triage`, côté développeurs, relit votre ticket et **liste les questions** à vous poser.

**Ce que vous décidez**
- Le contenu des stories : rien n'est créé sans votre validation ; tout arrive en **brouillon étiqueté** « proposé par IA » (P13).
- Les règles métier : aucun agent n'en invente.
- Les réponses aux questions ouvertes.

**Ce qu'on attend de vous** — un ticket qui avance vite contient :

| Élément | Exemple (Atlas, module `facturation`) |
|---|---|
| Le besoin et pour qui | « Les comptables d'Exemplia doivent pouvoir exporter les factures d'un mois. » |
| Des exemples concrets | Un mois avec 3 factures ; un mois sans facture |
| Les cas limites | Facture annulée ; avoir ; changement de taux de TVA en cours de mois |
| Le hors périmètre | « Pas d'envoi par courriel dans cette story » |
| Des critères vérifiables | « Étant donné… Quand… Alors… » |
| Les liens | Page du wiki, ticket parent, maquette |

**Pièges**
- Valider un lot de stories en bloc sans les relire.
- Laisser une question sans réponse : le développement attend.
- Prendre une spec générée pour une spec validée.

À lire : [06](06-cycle-de-vie-d-un-ticket-avec-l-ia.md), [11](11-documentation-produite-avec-l-ia.md).

---

## 4. Développeur

**Ce que les agents font pour vous**
- `ticket-triage` : reformulation, localisation dans le code, cause candidate, plan, risques, questions ([modèle](modeles/modele-rapport-de-triage.md)).
- `feature-implement` et `bug-fix` : découpage en tranches TDD, délégation à `implementer`, relecture intermédiaire.
- `self-review` : relit votre diff local avant le push, corrige ce qui est évident, liste ce qui est à décider et la dette.
- `review-fix` : traite **un** fil de revue (plan validé → correction → vérification → résumé validé).
- Documentation : `spec-writer`, skills `migration-note`, `adr`, diagrammes.

**Ce que vous décidez** : le plan, les tranches, l'acceptation de chaque modification, **le commit, le push, la PR**, les réponses aux fils de revue, les mandats d'autonomie que vous accordez.

**Ce qu'on attend de vous**
1. Valider le plan **avant** tout code (P3).
2. Vérifier que chaque comportement a été vu **rouge puis vert** (P7).
3. Exiger les preuves (P11).
4. **Relire tout le diff.**
5. Un sujet par session, par branche, par PR (P8).
6. Commits conformes, `Refs:` et `Corrige:` ([12](12-conventions-git-et-tracabilite.md)).
7. Ne jamais confier de données réelles ni de secret.
8. Remonter les défauts de doctrine par PR, pas par copie locale.

**Pièges** : accepter un plan flou ; laisser l'agent deviner une règle ; committer sans relire ; dire au relecteur ce qu'il doit trouver ; laisser une session dériver sur plusieurs sujets.

À lire : [07](07-guide-pratique-du-developpeur.md), [08](08-bibliotheque-de-prompts.md), [10](10-tdd-et-implementation-par-tranches.md), [12](12-conventions-git-et-tracabilite.md).

---

## 5. Architecte

**Ce que les agents font pour vous**
- `review-coordinator` : point d'entrée **unique** de toute revue formelle. Il cadre (SHA, base, périmètre, doctrine du dépôt), fait relire par des workers neufs, chacun sur une dimension (`review-back`, `review-front`, `review-tests`, `review-security`, `review-architecture`, `review-integration`, `review-platform`), consolide, propose un **découpage en lots**.
- `bug-hunter`, `repo-audit`, `portfolio-audit` : campagnes de découverte et audits, avec contre-vérification anti-faux-positifs.
- `brainstorm`, `spec-writer` : options d'architecture, ADR ([modèle](modeles/modele-adr.md)).

**Ce que vous décidez**
- Le **go de publication** d'une revue, qui couvre son contenu **et** le découpage en lots.
- La création des tickets de dette issus des revues ([modèle](modeles/modele-ticket-issu-de-revue.md)).
- Le lancement des campagnes (coût annoncé, confirmation explicite).
- La qualification des findings : confirmé ou faux positif (G6).
- Les arbitrages des zones grises entre code et décisions écrites (P12).

**Ce qu'on attend de vous**
- Donner au cadrage ce que l'agent ne peut pas deviner : base du diff, modules dans le périmètre, traitement du préexistant, emplacement des specs et ADR (idéalement déjà dans le fichier d'instructions, G2).
- Lire la **matrice de couverture avant les findings**.
- Ne pas orienter les workers : le périmètre, jamais l'hypothèse (P9).
- Tenir à jour les ADR : ce qui n'est pas écrit sera contesté par les relecteurs.

**Pièges** : publier sans relire le découpage ; accepter un rapport sans SHA ; ignorer les `non concluant` ; multiplier les passes au lieu de renforcer la `self-review`.

À lire : [09](09-revue-de-code-assistee.md), [17](17-limites-risques-et-anti-patterns.md).

---

## 6. Architecte-DevOps

**Ce que les agents font pour vous**
- `ci-change` : modifie la configuration de CI, la valide localement (syntaxe, règles de déclenchement, dépendances entre jobs, variables, images épinglées), annonce les effets (déclencheurs, fréquence, durée), et prépare une PR.
- `ops-change` : modifie les fichiers de déploiement (manifests, valeurs par environnement, applications GitOps), **valide par rendu local**, produit le **diff de rendu** par environnement, signale champs immuables et politiques de synchronisation, prépare une PR.
- `review-platform` : relit le **rendu**, pas seulement le gabarit.
- Skills : `ci-pipeline`, `deployment-manifests`, `gitops`, `devops-architecture`, `observability-ops`.

**Ce que vous décidez** : chaque changement (branche et PR après votre validation) ; l'environnement cible (le plus bas d'abord) ; les promotions entre environnements.

**Règles absolues**
- Aucun push sur la branche principale.
- **Aucune** commande d'agent sur un environnement : seul l'outil de déploiement GitOps applique (G3).
- Aucun gate de CI désactivé « en passant ».
- Aucun secret en clair : coffre à secrets uniquement.

**Ce qu'on attend de vous** : rendre visible le statut de CI dans la PR ; outiller les conventions (G5) ; documenter le mode dégradé de publication ; tenir l'inventaire des connecteurs avec le mainteneur.

**Pièges** : un agent qui suppose une autre forge ou une autre CI (anti-pattern AP-5) ; valider un diff de gabarit sans regarder le diff de rendu ; donner à un agent des identifiants d'environnement « pour vérifier ».

À lire : [13](13-connecteurs-et-integrations.md), [15](15-mise-en-place-technique.md).

---

## 7. Testeur et QA

**Ce que le dispositif vous apporte**
- Chaque critère d'acceptation est relié à **au moins un test automatique** : la table « critère → test » figure dans le résumé de `feature-implement` et dans la description de PR.
- Les résumés listent explicitement ce qui **n'est pas couvert**.
- Les descriptions de PR contiennent les **tests exécutés** avec leurs résultats (P11).
- `review-tests` vérifie que chaque comportement modifié a un test pertinent.

**Ce que vous pouvez demander**
- À `story-writer` : reformuler des critères non testables, proposer des cas limites.
- À `ticket-triage` : la liste des zones impactées d'un ticket, pour cibler la recette.
- Au skill `user-doc` : un guide ou des notes de version pour la recette.
- Au développeur : la table « critère → test ».

**Ce que vous décidez** : la recette fonctionnelle, l'acceptation ou le refus d'une livraison, les cas de test exploratoires.

**Pièges** : croire qu'un test automatique remplace la recette — il vérifie ce qui a été spécifié, pas ce qui a été oublié ; accepter des tests qui vérifient l'implémentation plutôt que le comportement.

À lire : [10](10-tdd-et-implementation-par-tranches.md), [06](06-cycle-de-vie-d-un-ticket-avec-l-ia.md).

---

## 8. Chef de projet et manager

**Ce qu'il faut savoir**
- L'IA **accélère** la lecture, la préparation, la documentation et la relecture ; elle ne supprime ni les validations humaines, ni la durée de la CI, ni la recette.
- Les **questions ouvertes au métier** sont souvent le premier facteur de délai : elles deviennent visibles plus tôt.
- Les campagnes d'audit sont **coûteuses** : elles s'annoncent et se confirment.
- Le dispositif demande du **temps de maintenance** (doctrine, connecteurs, formation).

**Ce que vous décidez** : les priorités, le temps alloué au pilote, à la formation et au mainteneur de la doctrine, l'arbitrage des campagnes.

**Indicateurs utiles** ([22](22-mesure-et-amelioration-continue.md))
- Taux de findings confirmés et de faux positifs.
- Nombre de passes de revue par PR.
- Délai entre ouverture et merge des PR.
- Défauts échappés en recette ou en production.
- Tendances d'activité via `team-metrics` : **tendances d'équipe uniquement**.

**Pièges** : mesurer la productivité individuelle (AP-24) ; réduire la relecture humaine au motif que « l'IA a relu » ; promettre des gains chiffrés avant le pilote.

---

## 9. Responsable sécurité et conformité

**Ce que le dispositif met en place**
- Séparation lecture / action (P4) ; contenu lu traité comme donnée (P5).
- Un canon de sécurité unique (`security-checklist`) appliqué à l'écriture **et** à la relecture ; la dimension sécurité est **toujours** relue (`review-security`) ; un 🔴 bloquant de sécurité bloque même s'il est préexistant.
- Droits minimaux par agent (P6) ; aucune action sur les environnements (G3) ; confirmations actives (G4).
- Jetons des connecteurs en variables d'environnement, portée minimale ; secrets dans le coffre à secrets.

**Ce que vous décidez**
- Les fournisseurs de modèles autorisés (localisation, rétention, usage des données pour l'entraînement).
- La charte d'usage ([modèle](modeles/modele-charte-usage-ia.md)) et les données interdites.
- Les connecteurs autorisés et leurs portées.
- La conduite à tenir en cas d'incident (secret exposé, injection suivie).

**Points à surveiller**
- Auto-acceptation sur les postes (AP-15).
- Données réelles envoyées au modèle : souvent aucune barrière technique, seulement la discipline.
- Hétérogénéité des versions de doctrine entre postes (AP-1).
- Obligations RGPD et AI Act ; mention dans votre système de management de la sécurité (par exemple ISO 27001).

À lire : [14](14-securite-confidentialite-et-conformite.md), [13](13-connecteurs-et-integrations.md), [17](17-limites-risques-et-anti-patterns.md).

---

## 10. Sponsor et direction

**Ce que le dispositif apporte**
- Une adoption **encadrée** de l'IA, avec des règles écrites, des responsabilités humaines claires et des traces (PR, commits, rapports).
- Une qualité **mesurable** : findings confirmés, défauts échappés, délais.
- Une doctrine **réutilisable** d'une équipe à l'autre.

**Ce que vous décidez**
- L'ambition et le périmètre : pilote, extension, généralisation ([20](20-feuille-de-route-d-adoption.md)).
- Le budget : licences ou consommation de modèles, temps du mainteneur, temps de formation.
- La politique d'entreprise : fournisseurs autorisés, données interdites, conformité.
- Les critères de succès du pilote, **avant** de le lancer.

**Ce qu'on attend de vous**
- Nommer un **mainteneur de la doctrine** et lui donner du temps (AP-25).
- Protéger l'équipe des métriques individuelles.
- Accepter une phase d'apprentissage où la vitesse baisse avant de monter.
- Arbitrer les décisions de gouvernance qui dépassent l'équipe.

**Pièges** : attendre un gain immédiat ; déployer partout sans pilote (AP-23) ; confondre volume de code produit et valeur livrée.

À lire : [01](01-vision-et-principes.md), [20](20-feuille-de-route-d-adoption.md), [22](22-mesure-et-amelioration-continue.md).

---

## 11. Mainteneur de la doctrine

**Ce que vous maintenez**
- Le **dépôt de doctrine** : agents, skills, instructions communes, modèles, en-têtes de version ([21](21-gouvernance-de-la-doctrine.md)).
- Les **versions** publiées (SemVer), le journal des changements, la procédure de distribution.
- Le **registre** de la doctrine : agents, skills, connecteurs, propriétaires ([modèle](modeles/modele-registre-doctrine.md)).
- Le gabarit du fichier d'instructions des dépôts ([modèle](modeles/modele-fichier-instructions-depot.md)).

**Ce que vous décidez** (avec les architectes)
- L'acceptation des PR de doctrine.
- L'ajout ou le retrait d'un agent ou d'un skill ([modèle d'agent](modeles/modele-agent.md), [modèle de skill](modeles/modele-skill.md)).
- Les items ajoutés au plancher à partir des findings récurrents (G6).
- Les migrations de format (rapports, identifiants) et leur note.

**Ce qu'on attend de vous**
1. Dérouler l'**audit de cohérence** chaque trimestre et à chaque version ([17 — section 8](17-limites-risques-et-anti-patterns.md#8-audit-de-cohérence-de-votre-dispositif)).
2. Garder la doctrine **neutre** : aucun nom de forge, d'outil ou de harnais dans les skills ; la configuration propre à chaque projet est déclarée dans son fichier d'instructions.
3. Vérifier la cohérence agents ↔ skills (droits, listes de skills à appliquer, fichiers cités).
4. Suivre les dépréciations des connecteurs.
5. Tenir la FAQ et l'onboarding à jour ([16](16-faq-et-depannage.md), [18](18-onboarding.md)).

**Pièges** : accepter des corrections locales « en attendant » ; ajouter des agents à chaque demande ; changer un format sans migration (AP-13) ; laisser des incohérences internes s'accumuler (AP-8).

---

## 12. Tableau rôle par agent

● = utilisateur principal · ○ = utilisateur occasionnel ou destinataire des sorties · — = non concerné

| Agent | PO/BA | Dév | Archi | DevOps | QA | Manager | Sécurité | Sponsor | Mainteneur |
|---|---|---|---|---|---|---|---|---|---|
| `story-writer` | ● | ○ | ○ | — | ○ | — | — | — | ○ |
| `spec-writer` | ● | ○ | ● | ○ | ○ | — | — | — | ○ |
| `brainstorm` | ○ | ○ | ● | ○ | — | ○ | — | ○ | ○ |
| `ticket-triage` | ○ | ● | ○ | — | ○ | — | — | — | ○ |
| `feature-implement` | — | ● | — | — | ○ | — | — | — | ○ |
| `bug-fix` | — | ● | — | — | ○ | — | — | — | ○ |
| `implementer` (caché) | — | ● | — | — | — | — | — | — | ○ |
| `self-review` | — | ● | — | ○ | — | — | — | — | ○ |
| `review-coordinator` | — | ○ | ● | ○ | ○ | — | ○ | — | ○ |
| `review-back`, `review-front`, `review-tests` (cachés) | — | ○ | ● | — | ○ | — | — | — | ○ |
| `review-security` (caché) | — | ○ | ● | ○ | — | — | ● | — | ○ |
| `review-architecture`, `review-integration` (cachés) | — | ○ | ● | ○ | — | — | — | — | ○ |
| `review-platform` (caché) | — | — | ○ | ● | — | — | ○ | — | ○ |
| `review-fix` | — | ● | ○ | ○ | — | — | — | — | ○ |
| `bug-hunter` | — | ○ | ● | — | ○ | ○ | ○ | — | ○ |
| `repo-audit` | — | ○ | ● | ○ | — | ○ | ○ | ○ | ● |
| `portfolio-audit` | — | — | ● | ○ | — | ○ | ○ | ○ | ● |
| `ci-change` | — | ○ | ○ | ● | — | — | ○ | — | ○ |
| `ops-change` | — | — | ○ | ● | — | — | ○ | — | ○ |

**Skills souvent utilisés directement par rôle**

| Rôle | Skills |
|---|---|
| PO / BA | `spec-from-business-doc`, `doc-converter`, `functional-spec-template`, `user-doc` |
| Développeur | `tdd`, `git-conventions`, `review-thread-fix`, skills de stack, `migration-note`, `diagram-flow` |
| Architecte | `review-protocol`, `review-publication`, `architecture-review-checklist`, `adr`, `diagram-c4`, `audit-method` |
| Architecte-DevOps | `ci-pipeline`, `deployment-manifests`, `gitops`, `devops-architecture`, `observability-ops` |
| Testeur / QA | `test-coverage-checklist`, `user-doc`, `accessibility-checklist` |
| Manager, sponsor | `team-metrics` (tendances d'équipe uniquement) |
| Sécurité | `security-checklist` |
| Mainteneur | `common-doctrine`, `subagent-driven-development`, `audit-method`, tous les canons |

---

## 13. Adapter à votre contexte

| Point de variation | Question à trancher | Recommandation |
|---|---|---|
| Rôles cumulés | Petite équipe : une personne tient plusieurs rôles ? | Normal ; garder la séparation **des décisions** (celui qui écrit le code ne publie pas seul la revue de sa propre PR) |
| Architecte-DevOps absent | Qui valide les changements de plateforme ? | L'architecte, avec `ops-change` en lecture seule tant qu'aucun spécialiste n'est désigné |
| Mainteneur de la doctrine | Temps plein ou partiel ? | Partiel au démarrage (environ un jour par semaine pendant le pilote), puis selon le nombre d'équipes |
| Testeur | Rôle dédié ou recette par la PO ? | Peu importe le titre : quelqu'un d'autre que l'auteur fait la recette |
| Droits par rôle | Configurer les agents disponibles selon le profil ? | Oui si le harnais le permet : PO sans agents qui écrivent du code ; agents plateforme réservés aux profils DevOps |

**Décision à prendre : qui publie les revues assistées.**

| Option | Pour | Contre |
|---|---|---|
| A — Toujours l'architecte | Cohérence, regard global | Goulot d'étranglement |
| B — Tout relecteur formé (checklist d'onboarding signée) | Fluide | Hétérogénéité au début |
| C — L'auteur de la PR pour sa propre revue | Rapide | Conflit d'intérêt ; contraire à la séparation des décisions |

**Recommandation** : A pendant le pilote, puis B.

---

## 14. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md)
- [04 — Catalogue des agents](04-catalogue-des-agents.md)
- [05 — Catalogue des skills](05-catalogue-des-skills.md)
- [06 — Cycle de vie d'un ticket avec l'IA](06-cycle-de-vie-d-un-ticket-avec-l-ia.md)
- [18 — Onboarding](18-onboarding.md)
- [20 — Feuille de route d'adoption](20-feuille-de-route-d-adoption.md)
- [21 — Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md)
- [22 — Mesure et amélioration continue](22-mesure-et-amelioration-continue.md)
