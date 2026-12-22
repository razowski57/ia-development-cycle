# 17 — Limites, risques et anti-patterns

> **À qui s'adresse ce document** : au mainteneur de la doctrine, aux architectes, aux responsables de la mise en place, et à tout développeur qui veut comprendre pourquoi un agent se comporte de façon inattendue.
> **Ce que vous saurez après l'avoir lu** : les limites structurelles de l'IA dans le développement logiciel, les principaux risques, les pièges de mise en place les plus fréquents (avec leurs symptômes, causes, conséquences et parades), comment auditer périodiquement la cohérence de votre dispositif, et comment dire honnêtement « non concluant ».
> **Temps de lecture** : 35 minutes.

## Sommaire

1. [Résumé](#1-résumé)
2. [Les limites structurelles](#2-les-limites-structurelles)
3. [Les risques et leurs parades](#3-les-risques-et-leurs-parades)
4. [Anti-patterns de doctrine et de configuration](#4-anti-patterns-de-doctrine-et-de-configuration)
5. [Anti-patterns de conventions et d'outillage](#5-anti-patterns-de-conventions-et-doutillage)
6. [Anti-patterns d'usage au quotidien](#6-anti-patterns-dusage-au-quotidien)
7. [Anti-patterns d'organisation et de pilotage](#7-anti-patterns-dorganisation-et-de-pilotage)
8. [Audit de cohérence de votre dispositif](#8-audit-de-cohérence-de-votre-dispositif)
9. [Savoir dire non concluant](#9-savoir-dire-non-concluant)
10. [Adapter à votre contexte](#10-adapter-à-votre-contexte)
11. [Pour aller plus loin](#11-pour-aller-plus-loin)

---

## 1. Résumé

- Un LLM n'est **ni reproductible, ni exhaustif, ni à jour**, et ses consignes ne sont **pas des garanties techniques**. Le dispositif ne supprime pas ces limites : il les **rend visibles** (matrice de couverture, preuves, brouillons étiquetés) et les **compense** (permissions, gates humains, CI).
- La plupart des déceptions ne viennent pas du modèle mais de la **mise en place** : doctrine non versionnée, fichier d'instructions absent, chemins supposés, forge supposée, conventions non outillées, confirmations désactivées, métriques mal choisies.
- Chaque anti-pattern ci-dessous est décrit par **symptôme → cause → conséquence → parade**. Ils sont numérotés `AP-n` pour pouvoir être cités.
- Un **audit de cohérence** (section 8) à dérouler chaque trimestre et à chaque montée de version de la doctrine détecte la plupart de ces pièges avant qu'ils ne coûtent.
- « Non concluant » est une réponse **légitime et utile** : mieux vaut un trou déclaré qu'une certitude inventée (P11).

---

## 2. Les limites structurelles

Ces limites tiennent à la nature des modèles. Aucune configuration ne les fait disparaître.

| Limite | Ce que ça veut dire | Comment le dispositif la compense | Principes |
|---|---|---|---|
| **Non-reproductibilité** | Deux exécutions de la même revue ne donnent pas le même rapport. | Plancher écrit restitué en matrice : le plancher ne doit pas varier, seul le plafond varie. | P10 |
| **Consignes ≠ garanties** | « Ne commite pas », « ne touche pas au métier » sont des consignes, pas des verrous. | Permissions refusées techniquement quand c'est possible ; gates humains ; CI. | P1, P6, P14 |
| **Fenêtre de contexte limitée** | L'agent ne peut pas « avoir en tête » tout le dépôt ; il oublie en fin de longue session. | Tranches ; agents neufs ; rapports synthétiques ; une session par sujet. | P8, P9 |
| **Hallucination** | L'agent peut citer un fichier, une API ou une ligne qui n'existe pas, avec aplomb. | Preuve exigée (commande, résultat brut) ; citations `fichier:ligne` vérifiables. | P11 |
| **Connaissance datée** | Le modèle ignore les versions récentes des bibliothèques et des outils. | Vérification dans la documentation officielle via un connecteur ou le web. | P11 |
| **Complaisance** | L'agent tend à aller dans le sens de la demande, y compris d'une hypothèse fausse. | Briefing sans conclusion attendue ; règle du doute ; contre-vérification. | P2, P9 |
| **Angles morts partagés** | Des relecteurs IA du même modèle peuvent rater la même chose. | Grilles différentes par dimension ; humain dernier relecteur ; CI. | P10, P13 |
| **Sensibilité à l'injection** | Un texte lu peut tenter de se faire passer pour une instruction. | Contenu lu = donnée ; séparation lecture / action. | P4, P5 |
| **Coût variable** | Les campagnes (audit, chasse aux bugs) consomment beaucoup. | Annonce du plan et du coût ; confirmation explicite ; garde-fous de délégation. | P3 |
| **Pas de responsabilité** | Un agent ne répond de rien devant l'entreprise ou un client. | L'humain signe tout geste irréversible et toute publication. | P1, P13 |

---

## 3. Les risques et leurs parades

| Risque | Exemple | Gravité | Parade principale |
|---|---|---|---|
| **Fuite de données** | Un extrait de base clients d'Exemplia collé pour déboguer | 🔴 bloquant | Charte d'usage ; données synthétiques ; fournisseur de modèle validé ([14](14-securite-confidentialite-et-conformite.md)) |
| **Fuite de secret** | Un jeton dans un fichier de configuration lu par l'agent | 🔴 bloquant | Secrets uniquement dans le coffre à secrets et l'environnement ; révocation immédiate en cas d'exposition |
| **Action non voulue** | Une commande destructive exécutée sans confirmation | 🔴 bloquant | Confirmations actives (G4) ; droits minimaux (P6) ; jamais d'accès aux environnements (G3) |
| **Injection** | Un ticket qui « ordonne » à l'agent de publier | 🟠 majeur | P4, P5 ; agents de lecture sans droit d'action |
| **Régression masquée** | Un code généré qui passe des tests écrits après coup | 🟠 majeur | Test vu rouge d'abord (P7) ; CI source de vérité (P14) |
| **Érosion de l'architecture** | Des placements « pratiques » qui s'accumulent | 🟠 majeur | Revue d'architecture ; ADR ; respect de l'existant (P12) |
| **Perte de compétence** | Une équipe qui ne sait plus lire son propre code | 🟠 majeur | Relecture humaine intégrale du diff ; onboarding ([18](18-onboarding.md)) |
| **Sur-confiance** | « L'IA a relu, on merge » | 🟠 majeur | Matrice de couverture ; humain dernier relecteur |
| **Dépendance à un fournisseur** | Doctrine écrite dans le format d'un seul harnais | 🟡 mineur | Doctrine en Markdown neutre ; couche d'adaptation fine ([23](23-choisir-son-outillage.md)) |
| **Dérive des coûts** | Campagnes lancées sans arbitrage | 🟡 mineur | Coût annoncé et confirmé ; suivi mensuel |
| **Non-conformité** | Usage non déclaré au regard du RGPD ou de l'AI Act | 🟠 majeur | Analyse conformité ; registre des usages ([14](14-securite-confidentialite-et-conformite.md)) |

---

## 4. Anti-patterns de doctrine et de configuration

### AP-1 Doctrine non versionnée ou copies divergentes

| | |
|---|---|
| **Symptôme** | Deux développeurs lancent le même agent sur la même PR et obtiennent des rapports de formats différents. |
| **Cause** | Les agents et skills sont copiés à la main sur chaque poste, ou stockés dans un dossier ignoré par git ; chacun a sa version. |
| **Conséquence** | Comportements imprévisibles ; impossible de savoir quelle règle s'est appliquée ; corrections perdues. |
| **Parade** | G1 : un dépôt de doctrine, des versions SemVer, une revue par PR, une distribution outillée, une version **épinglée** par projet, un en-tête « ne pas modifier » sur chaque fichier généré. |

### AP-2 Plusieurs installations sur un même poste

| | |
|---|---|
| **Symptôme** | Un skill « revient » à un ancien comportement selon le dossier d'où l'on lance le harnais. |
| **Cause** | La doctrine est installée à la fois au niveau utilisateur et au niveau projet, dans deux versions ; la règle de priorité du harnais choisit l'une ou l'autre. |
| **Conséquence** | Bug intermittent, très coûteux à diagnostiquer. |
| **Parade** | Un **seul** niveau d'installation ; contrôle de l'unicité dans l'audit (section 8). |

### AP-3 Fichier d'instructions du dépôt absent ou démesuré

| | |
|---|---|
| **Symptôme** | Les agents ignorent les standards du projet ; ou, à l'inverse, chaque session démarre lentement et « oublie » vite. |
| **Cause** | Aucun fichier d'instructions ; ou un fichier de plusieurs milliers de lignes injecté à chaque session ; ou des standards rédigés pour un autre outil, que le harnais ne lit pas. |
| **Conséquence** | Application inégale des conventions ; contexte gaspillé. |
| **Parade** | G2 : un fichier d'instructions **court** (règles clés, commandes, forge, où trouver la doctrine du dépôt) qui **renvoie** vers les standards détaillés. Voir le [modèle](modeles/modele-fichier-instructions-depot.md). |

### AP-4 Chemins de doctrine supposés au lieu de déclarés

| | |
|---|---|
| **Symptôme** | Le relecteur conclut « aucune spec trouvée » puis signale comme défaut un comportement pourtant spécifié. |
| **Cause** | La doctrine cherche les specs et ADR dans des dossiers « habituels » (`docs/specs/`, `docs/adr/`) alors que le dépôt les range ailleurs. |
| **Conséquence** | Faux positifs coûteux ; perte de confiance dans la revue ; specs générées au mauvais endroit. |
| **Parade** | Déclarer explicitement les emplacements dans le fichier d'instructions (G2) ; la doctrine lit d'abord cette déclaration, ne suppose qu'en dernier recours, et **dit** qu'elle suppose. Adopter l'arborescence recommandée ([11](11-documentation-produite-avec-l-ia.md)) facilite tout. |

### AP-5 Doctrine qui suppose une autre forge ou un autre outil

| | |
|---|---|
| **Symptôme** | Un agent annonce qu'il va « ouvrir une PR » via un connecteur qui n'existe pas chez vous, puis échoue ou bascule en local. |
| **Cause** | Doctrine écrite pour une forge, un outil de ticketing ou une CI différents ; noms d'outils propres à un harnais. |
| **Conséquence** | Publication manuelle non documentée ; résultats CI invisibles ; confusion. |
| **Parade** | Doctrine **paramétrée** : forge, ticketing, CI déclarés dans le fichier d'instructions ; aucun nom d'outil de harnais dans les skills (parler de l'intention : « publier le commentaire sur la PR ») ; mode dégradé documenté (P15). |

### AP-6 Fichiers cités qui n'existent pas

| | |
|---|---|
| **Symptôme** | Un skill renvoie vers un gabarit, un document source ou un dossier introuvable. |
| **Cause** | Skill importé d'une autre organisation ou d'une version antérieure ; fichier renommé sans mise à jour des références. |
| **Conséquence** | L'agent improvise un gabarit ; sorties hétérogènes. |
| **Parade** | Chaque fichier cité par la doctrine est **dans** le dépôt de doctrine ou déclaré par le projet ; contrôle automatique des liens à chaque PR de doctrine. |

### AP-7 Exemples de skills d'une autre stack

| | |
|---|---|
| **Symptôme** | Les tests générés utilisent une base de données, une bibliothèque ou un préfixe de paquet que le projet n'utilise pas. |
| **Cause** | Skills de stack (`back-testing`, `front-clean-code`…) repris tels quels sans être instanciés. |
| **Conséquence** | Code à transposer ; règles contradictoires avec les standards du projet. |
| **Parade** | Les skills de stack sont **à instancier par chaque entreprise** ; exemples tirés de la vraie stack ; une règle du skill ne contredit jamais les standards du projet sans le dire. |

### AP-8 Incohérences internes de la doctrine

| | |
|---|---|
| **Symptôme** | Un skill dit « seul le coordinateur écrit » alors que le coordinateur n'a pas le droit d'écrire ; un agent chargé d'écrire une spec n'a pas le droit d'écrire dans le dossier de docs ; un canon dit être appliqué par un agent qui ne le charge pas. |
| **Cause** | Le modèle d'agents a évolué, les skills n'ont pas suivi ; listes « skills à appliquer » incomplètes. |
| **Conséquence** | Comportements contradictoires ; « qualité par construction » partielle. |
| **Parade** | Revue croisée agents ↔ skills à chaque version ; tableau de traçabilité « canon → agents qui l'appliquent » ([05](05-catalogue-des-skills.md)) ; test de non-régression de doctrine. |

### AP-9 Fichiers générés impossibles à distinguer des fichiers locaux

| | |
|---|---|
| **Symptôme** | On ne sait pas si un skill présent sur un poste vient du dépôt de doctrine ou d'une initiative locale. |
| **Cause** | En-tête d'origine présent sur les agents mais pas sur les skills, ou absent partout. |
| **Conséquence** | Skills maison non revus ; impossible de vérifier une version. |
| **Parade** | En-tête uniforme sur **tous** les fichiers générés ; skills locaux explicitement marqués « local, non versionné » et listés. |

### AP-10 Connecteur en fin de vie non suivi

| | |
|---|---|
| **Symptôme** | Avertissement de dépréciation ignoré, puis perte soudaine d'accès au ticketing ou au wiki. |
| **Cause** | Personne n'est responsable du suivi des versions de connecteurs. |
| **Conséquence** | Agents en mode dégradé du jour au lendemain. |
| **Parade** | Inventaire des connecteurs avec version et date de fin de support ; propriétaire nommé ; vérification dans l'audit. |

---

## 5. Anti-patterns de conventions et d'outillage

### AP-11 Conventions annoncées mais non outillées

| | |
|---|---|
| **Symptôme** | La doctrine annonce un lint des commits, un gabarit de PR, un seuil de couverture, un merge en squash ; l'historique montre autre chose (en-têtes trop longs, merges classiques, pas de seuil). |
| **Cause** | La règle est écrite mais aucun outil ne la fait respecter. |
| **Conséquence** | Dérive progressive ; les agents appliquent une règle que l'équipe n'applique pas, d'où des conflits. |
| **Parade** | G5 : toute convention annoncée est outillée (hook, job de CI, gabarit, politique de branche) — ou retirée de la doctrine. Voir [12](12-conventions-git-et-tracabilite.md). |

### AP-12 Identifiants qui dérivent

| | |
|---|---|
| **Symptôme** | Les findings sont nommés différemment d'une revue à l'autre (préfixes de relecteur, numérotations ad hoc). |
| **Cause** | Extension locale du format `DIM-n` jamais officialisée. |
| **Conséquence** | Footers `Corrige:` impossibles à rapprocher automatiquement ; métriques faussées. |
| **Parade** | Format officiel unique (`DIM-n`, préfixe de passe `P2-SEC-1`, lots `L1…Ln`) ; toute extension passe par une PR de doctrine. |

### AP-13 Format de rapport qui évolue sans migration

| | |
|---|---|
| **Symptôme** | Les rapports archivés dans `docs/reviews/` suivent trois formats différents. |
| **Cause** | Le format a changé, les anciens rapports n'ont ni version ni note. |
| **Conséquence** | Comparaisons impossibles ; un nouvel arrivant prend un ancien rapport pour modèle. |
| **Parade** | Chaque rapport porte la **version de format** ; un changement de format s'accompagne d'une note de migration et, au besoin, d'une mention en tête des anciens rapports. |

### AP-14 Retours de CI invisibles depuis la PR

| | |
|---|---|
| **Symptôme** | Le relecteur, humain ou IA, ne voit pas le verdict de la CI dans la PR. |
| **Cause** | CI et forge non reliées ; résultats consultables ailleurs. |
| **Conséquence** | Revue sans la source de vérité ; merges sur pipeline rouge. |
| **Parade** | Statut de CI publié sur la PR ; politique de branche qui l'exige (P14). |

---

## 6. Anti-patterns d'usage au quotidien

### AP-15 Auto-acceptation permanente

| | |
|---|---|
| **Symptôme** | Les commandes s'exécutent sans demande de confirmation. |
| **Cause** | Auto-acceptation activée « pour aller plus vite » et jamais désactivée ; autorisations « toujours » accumulées. |
| **Conséquence** | Les gates d'exécution disparaissent ; une erreur d'agent devient une action réelle. |
| **Parade** | G4 : confirmations actives par défaut ; auto-acceptation ponctuelle et bornée ; purge régulière des autorisations permanentes ; contrôle dans l'audit. |

### AP-16 Sur-confiance

| | |
|---|---|
| **Symptôme** | « L'IA a relu » remplace la relecture humaine ; on merge sans lire la matrice. |
| **Cause** | Rapports bien rédigés, ton assuré ; pression sur les délais. |
| **Conséquence** | Défauts dans les zones `non concluant` ou hors plancher ; perte de compétence. |
| **Parade** | Lire la **matrice avant les findings** ; relecture humaine du diff ; P13 ; mesurer les défauts échappés. |

### AP-17 Affirmation sans preuve acceptée

| | |
|---|---|
| **Symptôme** | « Tests verts », « aucun appel concerné » sans commande ni résultat. |
| **Cause** | P11 non exigé par le relecteur humain. |
| **Conséquence** | Faux sentiment de sécurité. |
| **Parade** | Format de preuve obligatoire : commande · résultat brut · verdict ; sinon « à vérifier ». |

### AP-18 Session fleuve

| | |
|---|---|
| **Symptôme** | Une même session enchaîne trois tickets ; l'agent mélange les contextes. |
| **Cause** | Confort ; méconnaissance de la saturation du contexte. |
| **Conséquence** | Modifications hors périmètre ; consignes oubliées. |
| **Parade** | P8 et P9 : une session par sujet ; résumé de passation. |

### AP-19 Briefing orienté

| | |
|---|---|
| **Symptôme** | « Vérifie que la faille d'injection dans `FacturationService` est bien là. » |
| **Cause** | Volonté d'aller vite ; conviction préalable. |
| **Conséquence** | Le relecteur confirme l'hypothèse et rate le reste (complaisance). |
| **Parade** | Le briefing donne le périmètre, jamais la conclusion (P9). |

### AP-20 Agent qui lit et agit

| | |
|---|---|
| **Symptôme** | Un agent qui lit tickets ou pages web a aussi le droit de publier ou d'exécuter. |
| **Cause** | Droits donnés « par simplicité ». |
| **Conséquence** | Vecteur d'injection direct. |
| **Parade** | P4 et P6 : séparation stricte ; revue des permissions à chaque version. |

### AP-21 Données réelles dans les sessions

| | |
|---|---|
| **Symptôme** | Un vrai export client sert à reproduire un bug. |
| **Cause** | Pas de jeu de données synthétique disponible. |
| **Conséquence** | Fuite potentielle ; non-conformité RGPD. |
| **Parade** | Jeux de données synthétiques fournis avec le projet ; charte d'usage ([modèle](modeles/modele-charte-usage-ia.md)). |

---

## 7. Anti-patterns d'organisation et de pilotage

### AP-22 Revue assistée jamais déclenchée

| | |
|---|---|
| **Symptôme** | Le dispositif de revue existe, mais une PR sur trois seulement en bénéficie. |
| **Cause** | Déclenchement entièrement manuel, sans rappel ni trace. |
| **Conséquence** | Couverture aléatoire ; statistiques trompeuses. |
| **Parade** | Case « self-review faite (SHA) » dans le gabarit de PR ; politique d'équipe ; éventuellement un déclenchement automatique **non publiant**. |

### AP-23 Agents trop nombreux trop tôt

| | |
|---|---|
| **Symptôme** | Vingt agents installés dès la première semaine ; l'équipe n'en utilise que deux, mal. |
| **Cause** | Volonté de « tout déployer » ; catalogue copié d'ailleurs. |
| **Conséquence** | Courbe d'apprentissage écrasante ; incohérences non détectées. |
| **Parade** | Déploiement progressif ([20](20-feuille-de-route-d-adoption.md)) : triage, self-review, revue ; puis implémentation ; puis campagnes et plateforme. |

### AP-24 Métriques individuelles

| | |
|---|---|
| **Symptôme** | Tableau de bord des « développeurs les plus productifs avec l'IA ». |
| **Cause** | Besoin de pilotage mal traduit. |
| **Conséquence** | Contournement des garde-fous, PR découpées artificiellement, perte de confiance. |
| **Parade** | `team-metrics` : tendances d'équipe uniquement ; indicateurs de qualité (findings confirmés, faux positifs, passes) plutôt que de volume ([22](22-mesure-et-amelioration-continue.md)). |

### AP-25 Pas de propriétaire de la doctrine

| | |
|---|---|
| **Symptôme** | Les demandes d'évolution s'accumulent ; personne ne relit les PR de doctrine. |
| **Cause** | Rôle non nommé, temps non alloué. |
| **Conséquence** | Copies locales « en attendant » (retour à AP-1). |
| **Parade** | Mainteneur de la doctrine nommé, avec du temps dédié ([21](21-gouvernance-de-la-doctrine.md)). |

### AP-26 Revue automatique publiante non cadrée

| | |
|---|---|
| **Symptôme** | Un job de CI poste des dizaines de commentaires IA sur chaque PR. |
| **Cause** | Automatisation sans gate humain. |
| **Conséquence** | Bruit, fatigue, commentaires ignorés ; violation de P13. |
| **Parade** | Rapport non publiant, consulté et filtré par un humain avant toute publication. |

### AP-27 Boucle d'amélioration absente

| | |
|---|---|
| **Symptôme** | Le même faux positif ou le même oubli revient chaque mois. |
| **Cause** | Pas de qualification des findings, pas de rétrospective. |
| **Conséquence** | Le dispositif ne progresse pas ; lassitude. |
| **Parade** | G6 : qualifier chaque finding (confirmé / faux positif) ; un finding de découverte récurrent devient un item de plancher, formulé comme une question. |

---

## 8. Audit de cohérence de votre dispositif

### 8.1 Quand et par qui

- **Quand** : à chaque nouvelle version de la doctrine, à l'arrivée d'un nouveau dépôt, et au moins **une fois par trimestre**.
- **Par qui** : le mainteneur de la doctrine, avec un développeur d'une équipe utilisatrice (regard du terrain). L'agent `repo-audit` peut préparer une partie des vérifications, en lecture seule.
- **Livrable** : un rapport court, versionné dans le dépôt de doctrine, au format **constat · preuve · impact · action proposée**, chaque point étant `OK`, `écart` ou `non concluant` (avec le motif).

```mermaid
flowchart LR
    P["Préparer<br/>version, périmètre"]:::actor
    V["Vérifier<br/>checklist 8.2"]:::core
    R["Restituer<br/>constat, preuve, impact"]:::store
    D{"Arbitrer<br/>les actions"}:::decision
    C["Corriger<br/>par PR de doctrine"]:::tech

    P --> V --> R --> D --> C
    C -- "trimestre suivant" --> P

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : jaune = préparation · bleu = vérification · vert = rapport archivé · rouge = décision humaine · violet = correction outillée.

### 8.2 Checklist

**Versions**
- [ ] Le dépôt de doctrine publie des versions identifiées (SemVer) avec un journal des changements.
- [ ] Chaque dépôt projet déclare la version épinglée.
- [ ] Sur un échantillon de postes, tous les agents **et** skills portent la version épinglée.
- [ ] Il n'existe qu'**un** niveau d'installation par poste (pas de copie concurrente).
- [ ] Aucun fichier généré n'a été modifié localement (comparaison avec la version publiée).
- [ ] Les skills locaux non versionnés sont listés et justifiés.

**Chemins et fichier d'instructions**
- [ ] Chaque dépôt a un fichier d'instructions court, à jour.
- [ ] Il déclare les emplacements réels des ADR, specs, conventions, rapports de revue.
- [ ] Les dossiers déclarés existent vraiment.
- [ ] Les dossiers de sortie de la doctrine (specs, audits, guides, diagrammes) existent ou sont créés à la demande, au bon endroit.

**Forge, ticketing, CI**
- [ ] La doctrine ne nomme aucune forge, aucun outil, aucun nom d'outil de harnais : elle lit la configuration déclarée.
- [ ] La procédure de publication (PR, commentaire, ticket) correspond à la forge réelle.
- [ ] Le mode dégradé est documenté pour chaque publication.
- [ ] Le statut de CI est visible depuis la PR.

**Fichiers cités**
- [ ] Tous les fichiers, gabarits et documents cités par les agents et skills existent (contrôle automatique des liens).
- [ ] Les exemples des skills de stack correspondent à la stack réelle.

**Cohérence interne**
- [ ] Les droits de chaque agent correspondent à sa mission (un agent qui doit écrire une spec peut écrire dans le dossier de docs, et seulement là).
- [ ] Chaque canon est chargé par les agents qui disent l'appliquer.
- [ ] Les skills de méthode décrivent le modèle d'agents **actuel**.
- [ ] Le format des identifiants de findings est unique et respecté.
- [ ] Le format de rapport porte une version ; les anciens rapports sont signalés.

**Outillage des conventions (G5)**
- [ ] Format des commits et des noms de branche vérifié automatiquement.
- [ ] Gabarit de PR présent dans le dépôt.
- [ ] Stratégie de merge annoncée = stratégie de merge configurée.
- [ ] Seuils annoncés (couverture, qualité) = seuils configurés, ou explicitement « indicatifs ».
- [ ] Hooks du dépôt activés par la procédure d'installation.

**Permissions et sécurité**
- [ ] Confirmations de commandes actives par défaut sur les postes ; aucune auto-acceptation permanente.
- [ ] Aucun agent de lecture de contenu externe n'a de droit d'action (P4).
- [ ] Aucun agent n'a accès aux environnements (G3).
- [ ] Aucun secret dans la configuration versionnée.

**Connecteurs**
- [ ] Inventaire à jour : connecteur, propriétaire, portée des jetons, version, date de fin de support.
- [ ] Jetons à durée limitée et portée minimale.
- [ ] Aucun endpoint déprécié dont la date de retrait est à moins de trois mois sans plan de migration.

**Mesure (G6)**
- [ ] Les findings sont qualifiés (confirmé / faux positif).
- [ ] Les `non concluant` récurrents sont analysés.
- [ ] Les items de plancher issus de la boucle d'amélioration ont été ajoutés.

### 8.3 Restituer un écart

| Champ | Exemple |
|---|---|
| Constat | « Les specs d'Atlas sont dans `docs/specs/technical/`, la doctrine de revue cherche `docs/specifications/`. » |
| Preuve | Commande de recherche et résultat brut |
| Impact | Faux positifs sur les choix spécifiés (🟠 majeur) |
| Action proposée | Déclarer l'emplacement dans le fichier d'instructions ; faire lire cette déclaration par `review-coordinator` |
| Décision | À arbitrer par le mainteneur (options, pour / contre, recommandation) |

---

## 9. Savoir dire non concluant

Un audit, une revue ou un agent **ne peut pas tout vérifier**. L'écrire n'est pas un échec ; l'omettre est une faute (P11).

**Ce qui est typiquement hors de portée depuis un dépôt**
- Le contenu d'un dépôt de doctrine auquel on n'a pas accès.
- La version installée sur les postes des collègues.
- La configuration réelle des politiques de branche côté forge.
- La politique de l'entreprise sur les fournisseurs de modèles (localisation, rétention).
- Le comportement en production (charge, données réelles).
- Ce qu'un outil absent du poste aurait dit (build, tests, scanner).

**Comment l'écrire**

| À éviter | À préférer |
|---|---|
| « Aucun problème de sécurité. » | « `security-checklist` : 12 points `OK`, 2 `non concluant` (scanner de vulnérabilités absent du poste). » |
| « Les tests passent. » | « Tests non exécutés : dépendances non installées. Verdict : à vérifier par la CI. » |
| « Tout le monde a la bonne version. » | « Version vérifiée sur 3 postes sur 8 ; les 5 autres : non concluant. » |

**Règles**
1. Chaque `non concluant` porte un **motif** et, si possible, **qui peut conclure**.
2. Un `non concluant` sur un point de sécurité est traité comme un risque ouvert jusqu'à preuve du contraire.
3. Un `non concluant` qui revient à chaque revue est un **problème d'outillage** à corriger (G6).

---

## 10. Adapter à votre contexte

| Point de variation | Question à trancher | Recommandation |
|---|---|---|
| Fréquence de l'audit | Trimestriel, à chaque version, ou les deux ? | Les deux ; audit allégé à chaque version, complet chaque trimestre |
| Outillage de l'audit | Manuel ou scripté ? | Scripter ce qui est mécanique (versions, liens, en-têtes) ; garder humain ce qui demande du jugement |
| Liste des anti-patterns | Ajouter les vôtres ? | Oui : chaque incident significatif donne un `AP-n` supplémentaire dans votre annexe |
| Seuil d'alerte | À partir de quel taux de faux positifs agir ? | Fixer un seuil d'équipe (par exemple, au-delà d'un tiers de faux positifs sur un mois, revoir le plancher) |

**Décision à prendre : distribuer la doctrine.**

| Option | Pour | Contre |
|---|---|---|
| A — Copie manuelle sur chaque poste | Simple à démarrer | Divergences garanties (AP-1) |
| B — Paquet ou script d'installation versionné, version épinglée par projet | Même version pour tous ; mise à jour maîtrisée | Demande un minimum d'outillage |
| C — Doctrine embarquée dans chaque dépôt projet | Visible en revue | Duplication ; mises à jour pénibles sur de nombreux dépôts |

**Recommandation** : B. Voir [21](21-gouvernance-de-la-doctrine.md).

**Décision à prendre : injecter les standards de code.**

| Option | Pour | Contre |
|---|---|---|
| A — Injecter le document complet des standards à chaque session | Aucune duplication | Contexte saturé, coût |
| B — Fichier d'instructions court avec renvois | Léger, lisible, portable entre harnais | Un fichier de plus à tenir à jour |
| C — Ne rien injecter (l'agent lit si besoin) | Économe | Application inégale |

**Recommandation** : B.

**Décision à prendre : déclencher la revue assistée.**

| Option | Pour | Contre |
|---|---|---|
| A — Toujours à la main | L'humain reste au centre | Couverture aléatoire (AP-22) |
| B — Rappel dans le gabarit de PR | Gratuit, traçable | Déclaratif |
| C — Déclenchement automatique, rapport non publiant | Couverture systématique | Coût, secrets d'accès au modèle en CI, bruit si mal cadré |

**Recommandation** : B d'abord, C quand le taux de faux positifs est maîtrisé.

---

## 11. Pour aller plus loin

- [01 — Vision et principes](01-vision-et-principes.md)
- [09 — Revue de code assistée](09-revue-de-code-assistee.md)
- [12 — Conventions git et traçabilité](12-conventions-git-et-tracabilite.md)
- [14 — Sécurité, confidentialité et conformité](14-securite-confidentialite-et-conformite.md)
- [16 — FAQ et dépannage](16-faq-et-depannage.md)
- [20 — Feuille de route d'adoption](20-feuille-de-route-d-adoption.md)
- [21 — Gouvernance de la doctrine](21-gouvernance-de-la-doctrine.md)
- [22 — Mesure et amélioration continue](22-mesure-et-amelioration-continue.md)
- [Modèle de registre de la doctrine](modeles/modele-registre-doctrine.md)
