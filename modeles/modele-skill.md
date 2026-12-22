# Modèle — fichier SKILL.md

> **À qui s'adresse ce modèle** : aux personnes qui écrivent ou font évoluer un skill dans le dépôt de doctrine — architectes, responsables techniques, développeuses et développeurs qui instancient un skill de stack.
>
> **Ce que vous saurez après l'avoir lu** : quelles métadonnées et quelles sections un `SKILL.md` doit contenir, comment les rédiger, comment relire un skill avant de le publier ; avec un exemple complet rempli.
>
> **Temps de lecture** : 15 minutes ; 1 à 3 jours pour rédiger et tester un skill de stack.

## Sommaire

- [Résumé](#résumé)
- [Quand utiliser ce modèle](#quand-utiliser-ce-modèle)
- [Arborescence d'un skill](#arborescence-dun-skill)
- [Gabarit à copier](#gabarit-à-copier)
- [Règles d'écriture](#règles-décriture)
- [Checklist de revue d'un skill](#checklist-de-revue-dun-skill)
- [Exemple rempli : test-coverage-checklist](#exemple-rempli--test-coverage-checklist)
- [Adapter à votre contexte](#adapter-à-votre-contexte)
- [Pour aller plus loin](#pour-aller-plus-loin)

## Résumé

- Un skill = un dossier `<nom>/` contenant un `SKILL.md` (obligatoire) et, si besoin, `references/`, `scripts/`, `assets/`.
- Le `SKILL.md` commence par deux métadonnées : `name` (identique au dossier) et `description` (le **déclencheur**).
- Sections recommandées : **But · Quand l'utiliser · Règles · Rationalisations refusées · Red flags · Vérification (preuves exigées) · Références**.
- Un skill est **court**, **impératif**, **testable**, et **n'énonce une règle qu'une fois** dans toute la doctrine.
- Il se publie par **PR sur le dépôt de doctrine** (G1), après relecture avec la checklist ci-dessous.

## Quand utiliser ce modèle

| Situation | Utiliser ce modèle ? |
|---|---|
| Un savoir réutilisable par plusieurs agents ou plusieurs projets | Oui |
| Instancier un skill de stack (`back-clean-code`, `front-testing`…) pour votre entreprise | Oui, avec la procédure de [../05-catalogue-des-skills.md](../05-catalogue-des-skills.md#6-instancier-les-skills-de-stack-pour-votre-entreprise) |
| Transformer un finding récurrent en item de plancher | Non : modifier le canon existant (une ligne de plus), par PR |
| Définir un rôle, ses droits, ses étapes | Non : c'est un agent, voir [modele-agent.md](modele-agent.md) |
| Une règle propre à un seul dépôt | Non : la mettre dans le fichier d'instructions du dépôt, voir [modele-fichier-instructions-depot.md](modele-fichier-instructions-depot.md) |

## Arborescence d'un skill

```
<nom-du-skill>/
├── SKILL.md              ← obligatoire, court (idéalement moins de 300 lignes)
├── references/           ← détails longs, lus seulement quand SKILL.md le demande
│   └── <sujet>.md
├── scripts/              ← gestes mécaniques reproductibles
│   └── <action>
└── assets/               ← gabarits à copier
    └── <livrable>.md.tmpl
```

## Gabarit à copier

````markdown
---
name: <nom-du-skill>
description: <Ce que fait le skill, en une phrase, avec son périmètre — ex. « Plancher de X d'une revue : A, B, C ».> Utilise ce skill pour <écrire… et/ou relire…>. Se déclenche pour "<mot 1>", "<mot 2>", "<mot 3>", "<terme anglais courant>". <Si confusion possible :> Ne pas confondre avec `<skill voisin>`, qui <rôle du voisin>.
---

# <Titre lisible du skill>

<Une ou deux phrases : nature du skill (méthode / canon / stack / plateforme / livrable),
qui l'utilise (écriture, relecture, les deux), ce qu'il ne couvre pas et où le trouver.>

> Le **comment** (posture, matrice, sévérité) vient de `review-protocol`.
> Le **comment écrire dans la stack** vient de `<skill de stack>`. Ici : le **quoi**.

## But

<Ce que le skill garantit quand il est appliqué. Un paragraphe.>

## Quand l'utiliser

- **Toujours** : <situations>.
- **Pas pour** : <situations voisines> → utiliser `<autre skill>`.
- **Exceptions** : <cas> — à confirmer avec l'humain, jamais décidées seul (P2).

## Règles

### <Famille de règles 1>

- **<Règle courte en gras>** : <explication en une phrase>.
- <Item de plancher formulé de préférence en question sur une propriété :
  « Pour chaque …, qu'est-ce qui garantit que … ? »>
- <Si vérifiable par un outil :> Preuve : `<commande>` — sortie lue.

### <Famille de règles 2>

- …

<Si le skill produit du code ou un document :>
Avant de produire <un pattern>, lire `references/<pattern>.md`.

## Rationalisations refusées (excuse → réfutation)

| Excuse | Réfutation |
|---|---|
| « <excuse réellement entendue> » | <pourquoi elle ne tient pas, et quoi faire à la place> |
| « … » | … |

## Red flags (s'arrêter)

- <Signal observable 1 — formulé comme un constat vérifiable>.
- <Signal observable 2>.

## Vérification (preuves exigées avant de dire « fait » ou « OK »)

1. <Preuve 1 : commande · résultat brut · verdict>.
2. <Preuve 2>.
3. Ce qui n'a **pas** pu être vérifié est listé explicitement, avec la méthode pour le
   confirmer — jamais de troncature silencieuse.

## Restitution (pour les canons)

Ligne de matrice de couverture : `<Dimension — item>` · verdict `OK` / `finding` / `N/A` (motivé) /
`non concluant` · preuve sous forme fixe.

## Références

| Fichier | Quand le lire |
|---|---|
| `references/<sujet>.md` | Avant de <geste>. |
| `scripts/<action>` | Pour <geste mécanique> ; sortie à joindre comme preuve. |
| `assets/<livrable>.md.tmpl` | Pour produire <livrable>. |
````

## Règles d'écriture

1. **La description est le déclencheur.** Quatre parties : ce que fait le skill, quand l'utiliser, mots déclencheurs entre guillemets (dans les langues réellement utilisées), frontières avec les voisins. Testez-la sur dix demandes qui doivent la déclencher et cinq qui ne doivent pas.
2. **Impératif et concret.** « Chaque branche ajoutée a un test », pas « il serait souhaitable de tester ».
3. **Une règle, un seul endroit.** Le canon énonce, le skill de stack traduit, l'agent orchestre. Si la règle existe déjà ailleurs, renvoyez-y.
4. **Questions sur des propriétés plutôt que pièges.** Un rappel (« pas de N+1 ») ne trouve que ce qu'il nomme ; une interrogation (« combien de requêtes cette lecture déclenche-t-elle pour N éléments ? ») trouve aussi ce que personne n'avait listé.
5. **Biais vers l'outil** (P11). Tout item vérifiable par un outil nomme la commande et la forme de preuve : **commande · résultat brut · verdict**.
6. **Écrire pour les deux côtés** (canons). Chaque règle doit pouvoir guider l'écriture **et** se restituer en ligne de matrice à la relecture.
7. **Exemples dans votre stack ou en pseudo-code.** Pas d'exemple dans une technologie que vous n'utilisez pas : l'agent le recopie.
8. **Divulgation progressive.** `SKILL.md` court ; le long dans `references/`, avec la consigne explicite « lire X avant Y ».
9. **Fichiers cités = fichiers existants.** Chemins relatifs au skill ; aucun chemin de poste ni de harnais en dur.
10. **Pas de doctrine cachée.** Pas de consigne qui contredit les principes P1-P15 (par exemple « pousse directement si les tests passent »).
11. **Aucun secret, aucune donnée réelle**, aucun nom de personne.
12. **Versionner.** Toute modification passe par PR sur le dépôt de doctrine ; une modification de canon est signalée dans les notes de version, car elle change à la fois l'écriture et la relecture.

## Checklist de revue d'un skill

À cocher par la personne qui relit la PR sur le dépôt de doctrine.

**Métadonnées et déclenchement**
- [ ] `name` est identique au nom du dossier, en minuscules avec tirets.
- [ ] La description contient : périmètre, « Utilise ce skill pour… », déclencheurs entre guillemets, frontière avec les voisins si besoin.
- [ ] Le test de déclenchement (10 positifs, 5 négatifs) a été fait ; résultat joint à la PR.

**Contenu**
- [ ] La famille est claire (méthode, canon, stack, plateforme, livrable, diagramme, équipe).
- [ ] Aucune règle n'est dupliquée d'un autre skill ou d'un agent.
- [ ] Les items de plancher sont formulés en questions sur des propriétés quand c'est possible.
- [ ] Chaque item vérifiable par outil nomme la commande et la forme de preuve.
- [ ] Rationalisations refusées, Red flags et Vérification sont présents (skill normatif).
- [ ] La règle finale « ce qui n'a pas pu être vérifié est listé » est présente.
- [ ] Les exemples sont dans la stack de l'entreprise (dans `references/`) ou en pseudo-code.
- [ ] Rien ne contredit P1-P15 ni G1-G6.

**Fichiers et liens**
- [ ] Tous les fichiers cités existent (contrôle automatique en CI du dépôt de doctrine).
- [ ] Les chemins sont relatifs au skill.
- [ ] Les scripts ont un mode d'emploi et un repli en cas d'échec.

**Intégration**
- [ ] Les agents qui doivent le charger le listent dans « Skills à appliquer ».
- [ ] Les cas de test de production et de relecture ont été rejoués (taux de détection, faux positifs).
- [ ] Les notes de version décrivent le changement et son impact.

## Exemple rempli : test-coverage-checklist

Un canon générique, transverse aux stacks, utilisé par l'agent qui écrit les tests et par `review-tests`.

````markdown
---
name: test-coverage-checklist
description: Plancher transverse de couverture de tests d'une revue (back et front) — chaque comportement ou branche modifié a un test pertinent, la frontière suit la méthode (une méthode modifiée s'évalue sur son comportement entier), assertions qui peuvent échouer, cas d'erreur et limites couverts, seuil de couverture indicatif sur les lignes modifiées. Utilise ce skill pour écrire des tests qui suivent le code et pour vérifier, en revue, que c'est le cas. Se déclenche pour "couverture", "coverage", "tests manquants", "branche non testée", "assertion", "test de régression". Ne pas confondre avec `tdd`, qui impose l'ordre d'écriture.
---

# Test coverage checklist

Canon **commun** et **transverse aux stacks** : le plancher de couverture partagé entre ceux qui
écrivent les tests et ceux qui les relisent (`review-tests`).

> Le **comment** (matrice, sévérité, origine des findings) vient de `review-protocol`.
> Le **comment tester dans la stack** vient de `back-testing` et `front-testing`.
> L'**ordre** (test d'abord) vient de `tdd`. Ici : le **quoi vérifier** sur la couverture d'un diff.

## But

Garantir que chaque comportement modifié par un diff est gardé par un test qui échouerait si ce
comportement cassait.

## Quand l'utiliser

- **Toujours** : à l'écriture des tests d'une tranche ; en revue de toute PR qui modifie du code
  de production.
- **Pas pour** : décider de l'ordre d'écriture → `tdd` ; choisir les outils de test → skills de stack.
- **Exceptions** : code généré, configuration pure — à confirmer avec l'humain.

## Règles

### Couverture des comportements, pas ordre d'écriture

- Le *test-first* n'est pas prouvable sur un diff : ne le réclame pas comme finding. Vérifie le
  résultat.

### La frontière suit la méthode

- **Exigence qualitative** : pour chaque méthode modifiée, quel test échouerait si son
  comportement d'ensemble cassait ? S'il n'y en a aucun, c'est un finding d'origine `périmètre`.
- **Seuil chiffré** : le pourcentage se calcule sur les lignes modifiées (ce que l'outillage sait
  produire de façon reproductible).

### Plancher

- **Branches** : pour chaque condition ajoutée ou changée, quel test exerce le côté vrai, et
  lequel le côté faux ?
- **Erreurs et limites** : que se passe-t-il avec une entrée vide, absente, nulle, négative, au
  maximum ? Lequel de ces cas est testé ?
- **Assertions** : si l'on remplaçait le corps de la méthode par une valeur constante, quel test
  échouerait ? (Pas de tautologie, pas de « ne lève pas » seul, pas de double vérifié contre
  lui-même.)
- **Tests désactivés** : aucun test ignoré, commenté ou focalisé laissé sans raison écrite.
- **Régression** : pour un correctif de bug, quel test échouait avant le correctif ?

### Préexistant

- Un manque de tests sur du code préexistant (hors méthodes modifiées) est toujours
  ⚪ suggestion, origine `préexistant`. On le signale, on ne le creuse pas.

### Seuil indicatif

- Rapporter le pourcentage de couverture des lignes modifiées quand l'outil le fournit
  (`references/coverage-commands.md`). Indicatif, jamais bloquant à lui seul.
- Outil indisponible → `N/A` motivé, jamais un chiffre inventé.

## Rationalisations refusées (excuse → réfutation)

| Excuse | Réfutation |
|---|---|
| « Les lignes que j'ai touchées sont couvertes. » | La méthode entière est du nouveau dès qu'on la modifie. Sans filet sur son comportement, la prochaine modification n'en aura pas non plus. |
| « La couverture est à 90 %, c'est bon. » | Un pourcentage élevé sur des assertions creuses ne garde rien. La pertinence prime sur le chiffre. |
| « Le cas d'erreur ne peut pas arriver. » | Alors le test est court à écrire et documente l'invariant. S'il arrive un jour, il sera détecté. |
| « J'ai désactivé ce test, il était instable. » | Un test instable se corrige ou se supprime avec un ticket. Ignoré, il masque une régression. |

## Red flags (s'arrêter)

- Une branche ajoutée par le diff sans aucun test.
- Une méthode modifiée sans filet, non signalée parce que « les lignes touchées sont couvertes ».
- Une assertion qui ne peut pas échouer.
- Un test focalisé ou ignoré laissé dans le diff.
- Un correctif de bug sans test de régression.
- Un manque sur du préexistant rapporté au-dessus de ⚪ suggestion.

## Vérification (preuves exigées avant de dire « OK »)

1. La suite de tests du périmètre a été lancée : commande · résultat brut · verdict.
2. Pour chaque branche ajoutée, le test qui l'exerce est cité (`fichier:ligne`).
3. Le pourcentage sur lignes modifiées est rapporté, ou `N/A` motivé.
4. Ce qui n'a pas pu être vérifié est listé, avec la méthode pour le confirmer.

## Restitution

Ligne de matrice : `Tests — couverture des comportements modifiés` · `OK` / `finding` / `N/A` /
`non concluant` · preuve (ex. « `make test` : 214 réussis, 0 échec · 87 % des lignes modifiées ·
branche `facture.estEmise` côté faux couverte par `EmissionTests:48` »).

## Références

| Fichier | Quand le lire |
|---|---|
| `references/coverage-commands.md` | Avant de calculer la couverture des lignes modifiées, pour la commande propre à chaque stack. |
````

Exemple de ligne produite en revue sur Atlas (PR n° 42, `PROJ-123`, SHA `a1b2c3d`) :

| Check (plancher) | Verdict | Preuve |
|---|---|---|
| Tests — couverture des comportements modifiés | finding (`TEST-1`) | `make test` : 214 réussis, 0 échec · 81 % des lignes modifiées · la branche « facture déjà émise » de `EmettreFactureHandler` n'est exercée par aucun test (`facturation/emission.ext:37`) |

## Adapter à votre contexte

- **Nom et langue** : gardez les noms génériques du catalogue (ils sont référencés partout) ; rédigez le corps dans la langue de l'équipe.
- **Longueur** : visez moins de 300 lignes pour `SKILL.md`. Au-delà, déplacez des sections vers `references/`.
- **Skills de stack** : remplacez le pseudo-code par des extraits de **votre** dépôt de référence, dans `references/`, et décrivez vos commandes réelles.
- **Sections facultatives** : « Restitution » ne concerne que les canons ; « Rationalisations refusées » peut être omis pour un skill purement descriptif (gabarit de document), mais jamais pour un skill normatif.
- **Métadonnées supplémentaires** : si votre harnais d'agents en accepte d'autres (version, licence, outils autorisés), ajoutez-les — mais gardez la version de la doctrine au niveau du dépôt de doctrine, pas skill par skill, sauf besoin avéré.

## Pour aller plus loin

- [../05-catalogue-des-skills.md](../05-catalogue-des-skills.md) — catalogue, section « Écrire un bon skill » et procédure d'instanciation.
- [modele-agent.md](modele-agent.md) — gabarit de définition d'agent.
- [modele-fichier-instructions-depot.md](modele-fichier-instructions-depot.md) — règles propres à un dépôt.
- [modele-matrice-de-couverture.md](modele-matrice-de-couverture.md) — format de restitution des canons.
- [../21-gouvernance-de-la-doctrine.md](../21-gouvernance-de-la-doctrine.md) — faire évoluer un skill par PR et le versionner.
- [../22-mesure-et-amelioration-continue.md](../22-mesure-et-amelioration-continue.md) — boucle finding récurrent → item de plancher.
