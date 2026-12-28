---
name: shared-test-coverage-checklist
description: Plancher transverse de couverture de tests d'une review (back .NET et front React) — chaque comportement/branche modifié a un test pertinent et efficace (il rougit si on inverse la branche), frontière à la méthode (une méthode modifiée s'évalue sur son comportement entier), assertions non tautologiques, cas d'erreur et edge couverts, vérification par mutation, coût d'un test mis en regard de ce qu'il protège, seuil de couverture indicatif sur les lignes modifiées. Utilise ce skill pour vérifier que les tests suivent le code, des deux stacks. Se déclenche pour "couverture", "coverage", "tests manquants", "branche non testée", "assertion", "efficacité des tests", "mutation", "test trop lent", "test inutile", "coût d'un test".
---

# Test Coverage Checklist

Skill **commun** et **transverse aux stacks** : le plancher de couverture de tests partagé entre
ceux qui écrivent les tests (test-first, `shared-tdd`) et ceux qui les reviewent (`review-back`,
`review-front`). S'applique au .NET (xUnit) **et** au React (Vitest/RTL).

> Le **comment** (matrice, sévérité, origine des findings) vient de `shared-review-protocol`. Le
> **comment tester** (patterns, AAA, doubles) vit dans `dotnet-testing` / `react-testing` et
> `shared-tdd` — ici, le **quoi vérifier sur la couverture** d'un diff.

## Principe : couverture des comportements, pas ordre d'écriture

On vérifie que **chaque comportement / branche / critère d'acceptation modifié a un test** — pas
l'ordre dans lequel les tests ont été écrits. Le *test-first* n'est **pas prouvable a posteriori**
sur un diff : ne le réclame pas comme un finding, vérifie la couverture du résultat.

**Un test se vérifie à l'efficacité, pas à l'existence.** Qu'un test existe, s'exécute et passe ne
dit rien de ce qu'il protège : une suite peut rester entièrement verte pendant qu'on inverse la
branche qu'elle est censée garder. La question du plancher n'est donc pas « y a-t-il un test ? »
mais « **lequel rougirait** si ce comportement cassait ? » — et elle se prouve
(§ « Vérifier par mutation »).

**Et un test se juge aussi à ce qu'il coûte.** L'exigence d'efficacité pousse à ajouter des tests ;
sa symétrique permet de demander qu'on en retire ou qu'on en réécrive
(§ « Challenger le coût d'un test »). Les deux se tiennent : l'efficacité prime, l'économie tranche
le reste.

## La frontière suit la méthode, pas la ligne

La frontière du périmètre est celle de `shared-review-protocol` § « Contextualiser les findings
dans le périmètre de travail » : **une méthode modifiée compte comme du nouveau en entier** — qui
modifie une méthode en endosse l'état. Pour la couverture, cela se traduit en deux exigences de
natures différentes, et les confondre produit soit du laxisme soit du bruit :

- **Exigence qualitative — le comportement entier de la méthode modifiée.** Les branches que le
  diff ajoute ou change doivent être testées (finding, comme avant) ; mais une méthode modifiée
  dont le comportement d'ensemble n'est gardé par aucun test se signale aussi — l'auteur vient d'y
  toucher sans filet, et la prochaine modification non plus n'en aura pas. Ce constat porte
  l'origine `périmètre` : la méthode est du nouveau.
- **Seuil chiffré — sur les lignes modifiées.** Le % outillé reste calculé sur les lignes du diff,
  parce que c'est ce que l'outillage sait produire de façon reproductible (coverlet, Vitest
  `--coverage`). Étendre le chiffre à la méthode entière demanderait un découpage que les outils ne
  rendent pas — l'exigence qualitative couvre ce que le chiffre ne voit pas.

**Le préexistant se signale, il ne se creuse pas.** Un manque de tests croisé sur du code
préexistant pendant la passe de signalement (le reste d'un fichier touché) se rapporte
**systématiquement en `suggestion`**, origine `préexistant` — visible pour alimenter la dette,
jamais bloquant, jamais creusé au plancher complet. Le plancher ci-dessous s'applique aux méthodes
du périmètre seulement.

## Plancher

- **Chaque branche modifiée a un test** : pour une condition ajoutée/changée, les deux côtés
  (vrai/faux) sont exercés. Une branche non couverte ajoutée par le diff est un finding.
- **Chaque méthode modifiée a un filet** : son comportement d'ensemble est gardé par au moins un
  test pertinent — pas seulement les lignes touchées (exigence qualitative ci-dessus).
- **Cas d'erreur et edge** : exception attendue, entrée invalide, collection vide, `null`, limites
  (0, négatif, débordement) — pas seulement le chemin passant.
- **Efficacité — chaque branche nouvelle a un test qui rougirait si on l'inversait** : pour chaque
  branche ajoutée ou changée, **nomme ce test** (fichier et nom du cas). Une branche dont aucun test
  nommable ne rougirait est non couverte, même si la ligne est exécutée et la suite verte : c'est un
  finding. Les formes fréquentes sont listées plus bas (§ « Ce qu'un test vert peut ne pas voir »).
- **Assertions pertinentes** : le test échoue vraiment si le comportement casse. Pas
  d'assertion **tautologique** (`expect(x).toBe(x)`), pas de test qui n'asserte que « ça ne lève
  pas », pas de mock vérifié contre lui-même.
- **Pas de test désactivé sans raison** : `[Skip]`, `Fact` commenté, `it.skip`/`it.only` oublié,
  `xit` — chacun est un finding (un `only` masque le reste de la suite).
- **Régression** : un correctif de bug a un test qui **échouait avant** le correctif (sinon rien ne
  garde la non-régression). La règle vaut dans les deux sens : un correctif qui **retire** quelque
  chose — une limite, une garde, un filtre, une validation — a un test qui **rougit si on le
  remet**. Sans lui, le retrait n'est gardé par rien : la prochaine fusion ou le prochain refactor
  le réintroduit, suite verte.
- **Coût** : un test, nouveau ou existant dans un fichier touché, dont le coût dépasse ce qu'il
  protège se questionne (§ « Challenger le coût d'un test »).

### Ce qu'un test vert peut ne pas voir

Les formes sous lesquelles un test existe sans protéger. Chacune est une question à poser au test,
pas un piège à reconnaître de mémoire :

- **Le choix entre deux issues.** Le code choisit entre deux messages, deux statuts, deux
  événements (« modifié » ou « aucun changement ») : le test asserte-t-il **laquelle** est sortie,
  ou seulement qu'il en est sorti une ? Inverser la condition doit rougir.
- **L'ordre publié comme contrat.** Deux refus, deux validations ou deux étapes dont l'ordre est
  documenté : un test échoue-t-il si on les permute ? Asserter la présence de chacun ne garde pas
  l'ordre.
- **La cardinalité.** Le contrat dit « un seul code d'erreur », « exactement N éléments » :
  l'assertion est-elle une égalité sur la collection entière, ou un `Contains` qui laisse passer
  tout ce qui s'ajoute à côté ?
- **Le retrait.** Un correctif a retiré une limite ou une garde : la remettre fait-il rougir un
  test (règle « Régression » ci-dessus) ?
- **Le double qui ignore ce que le code lit.** Un double (traducteur, horloge, client, dépôt) qui
  ne tient pas compte d'un paramètre que le code lui passe — une valeur par défaut, un filtre, une
  culture — rend le test aveugle à ce paramètre. Compare ce que le code lit à ce que le double
  honore.
- **La valeur recopiée au lieu de l'export réel.** Une route, une clé, un nom d'événement comparé
  à une chaîne écrite dans le test : si la constante de production change, le test continue de
  comparer deux copies. Il doit importer le symbole réel, ou l'écart doit être voulu et dit.
- **La promesse que l'assertion ne tient pas.** Le nom ou le commentaire d'un test annonce une
  détection (« détecte toute dérive du contrat ») : l'assertion la vérifie-t-elle réellement ? Un
  commentaire de test est une affirmation à vérifier comme une autre.
- **L'échec vérifié à la classe seulement.** Un test d'erreur qui n'asserte que le type de
  l'exception — une violation de contrainte de base, par exemple — passe quelle que soit la
  contrainte violée. Il doit identifier **laquelle** : nom de la contrainte, code, message.

## Vérifier par mutation

L'exigence d'efficacité est outil-vérifiable, et `shared-review-protocol` (« biais vers l'outil »)
veut alors que ce soit l'outil qui parle. La mutation est cet outil : on casse le code d'une ligne,
on relance la suite, et **une suite restée verte prouve qu'aucun test ne gardait cette ligne**.

- **Quand** : sur tout périmètre qui **ajoute ou change des branches**. Au moins **trois mutations d'une
  ligne**, choisies sur les branches du périmètre : inverser une condition, permuter deux issues ou
  deux éléments ordonnés, retirer une garde, remettre ce qu'un correctif a retiré, décaler une
  borne. Pas de mutation sur le préexistant non touché.
- **Où : uniquement dans un worktree privé**, créé par le worker pour cela puis supprimé par lui
  (`git worktree add --detach <chemin privé> <SHA revu>` … `git worktree remove --force <chemin privé>`). **Jamais
  dans un worktree partagé** : plusieurs workers lisent le même arbre en parallèle, et une mutation
  posée là fait rougir les suites des autres pour une raison qu'aucun d'eux ne connaît. C'est la
  seule écriture permise à un worker de review, elle se fait par commande, et rien n'en sort — ni
  commit, ni branche, ni fichier laissé derrière. Si le worktree privé ne peut pas être créé, on ne
  mute pas.
- **On ne mute que l'état exactement revu.** Le worktree privé est créé au SHA revu : il ne
  contient pas les modifications non commitées. **Quand l'état revu est l'arbre de travail non
  commité** — le cas nominal de l'auto-revue avant de pousser — **on ne mute pas** : la ligne
  d'efficacité est `non concluant`, motif *état revu non commité*. Muter quand même fausserait le
  verdict dans les deux sens — le test nouveau, absent du worktree, laisse la suite verte (faux
  finding), ou un test ancien rattrape la mutation (faux `OK`). Rejouer le diff non commité dans le
  worktree n'est pas une issue : c'est une écriture de plus, et rien ne garantit que l'arbre muté
  soit l'arbre revu. Le raisonnement sur le code des tests reste dû (« À défaut de mutation »).
- **Dépendances.** Un worktree neuf n'a ni `node_modules` ni `obj/` : il faut les restaurer dans
  le worktree privé avant de lancer quoi que ce soit, et cela relève du **budget d'exécution**.
  - **Hors ligne, depuis le cache local du poste** (`npm ci --offline`, `dotnet restore` servi par
    le cache NuGet global déjà peuplé) : permis par défaut. C'est le cas courant — le dépôt a déjà
    été restauré sur le poste.
  - **Par le réseau** : seulement si le briefing le dit.
  - **Après la restauration, lance les suites avec `--no-restore`** (`dotnet build --no-restore`,
    `dotnet test --no-restore`) : sans ce drapeau, la commande restaure elle-même et peut sortir sur le réseau
    sans que tu l'aies décidé.
  - Si la restauration hors ligne échoue (cache incomplet) et que le briefing n'autorise pas le
    réseau : on ne mute pas — ligne `non concluant`, motif *dépendances non restaurables hors
    ligne*, et le raisonnement « À défaut de mutation » reste dû.
- **Quoi lancer** : la **suite unitaire ciblée** sur le code muté. Pas de suite d'intégration lourde
  (base, conteneurs, navigateur), sauf si le briefing le permet explicitement.
- **Une mutation à la fois**, annulée avant la suivante ; la suite est d'abord constatée verte sans
  mutation, sinon le résultat ne prouve rien.
- **Lecture du résultat** : suite **rouge** sous mutation — la branche est gardée, on cite le test
  qui a rougi. Suite **verte** sous mutation — c'est un **finding**, qui porte la mutation (fichier,
  ligne, avant → après), la commande et sa **sortie brute**. Sa sévérité se calibre comme tout
  finding de tests : sur le comportement non couvert.
- **Sauf mutation équivalente, démontrée par écrit.** Une mutation peut n'avoir aucun effet
  observable : borne inatteignable, garde redondante avec une autre, valeur écrasée plus loin. La
  suite reste verte sans qu'aucun test ne manque. Ce n'est alors pas un finding, à condition que
  l'équivalence soit **démontrée** — pourquoi aucune entrée ne distingue le code muté de l'original
  — et écrite dans la preuve de la ligne. La mutation équivalente ne compte pas parmi les trois :
  on en joue une autre. **Une équivalence non démontrée se rapporte `à vérifier`**, jamais écartée
  sur une impression. Et une garde dont la mutation est équivalente est peut-être du code mort :
  cela se dit.
- **À défaut de mutation** (état revu non commité, worktree impossible, dépendances non
  restaurables, suite non exécutable sur le poste, budget du briefing) : raisonne sur le code du test — que lit l'assertion, que laisserait-elle passer ? — et
  **déclare-le comme un raisonnement**. Un défaut trouvé ainsi reste un finding, marqué comme
  déduit ; une absence de défaut trouvée ainsi n'est pas un `OK` vérifié (§ « Restitution »).

## Challenger le coût d'un test

Symétrique de l'exigence d'efficacité : un test qui coûte sans protéger est un défaut, au même titre
qu'un test absent. Il allonge la CI de tous, il se maintient, et il donne l'apparence d'un filet.
Questionne un test — **nouveau, ou existant dans un fichier touché** — qui est :

- **Cher pour ce qu'il protège** : un coût fixe élevé (création d'une base, démarrage d'un
  conteneur, migrations rejouées depuis zéro) payé à chaque cas, ou une durée qui dégrade
  sensiblement le job.
- **Sans objet** : il garde un état qui ne peut plus régresser — l'aller-retour d'une migration
  déjà appliquée sur la base de référence, un comportement retiré depuis.
- **En double** d'un voisin : après un changement de règle, deux tests sont devenus identiques dans
  ce qu'ils exercent et assertent.
- **Coûteux à maintenir** : un échafaudage que rien ne lit (un compteur qu'aucune assertion ne
  vérifie), ou un couplage à des détails d'implémentation qui casse à chaque refactor sans jamais
  signaler un défaut.

Ce que le constat porte :

- **Le coût mesuré contre le risque couvert** : durée, nombre de cas, part du job d'un côté ; ce
  que le test protège concrètement de l'autre. Puis une proposition : **retrait**, **fusion** (un
  test paramétré — une `Theory`, un `it.each` — au lieu de N cas copiés), ou **niveau de test moins
  cher** qui garde la même propriété.
- **Sévérité** : `suggestion` par défaut. `mineur` seulement si le coût est **mesuré** et
  significatif pour la CI, et que le test est du périmètre — ajouté ou modifié par le diff, ou
  alourdi par lui. Un test coûteux **préexistant** que le diff n'aggrave pas reste une `suggestion`
  d'origine `préexistant`, rapportée en passe de signalement et routée hors de la PR, comme tout
  le préexistant.
- **Garde-fou — l'efficacité prime sur l'économie.** Ne propose jamais de retirer un test qui
  serait **le seul à rougir** sous une mutation du plancher. Avant de proposer un retrait ou une
  fusion, nomme le test qui continue de garder la même propriété ; s'il n'y en a pas, la
  proposition devient « garder la propriété à un niveau moins cher », pas « retirer ».

**Exemple de référence — les tests de migration de schéma.** Une suite où chaque test crée une base
et rejoue toutes les migrations depuis zéro paie un coût fixe de plusieurs secondes par cas. Si
elle garde un aller-retour par migration, y compris pour celles déjà appliquées sur la base de
référence, l'essentiel de ce temps ne protège plus rien : ces migrations ne seront plus jamais
rejouées contre des données réelles. Une doctrine à trois niveaux garde la protection et rend le
temps :

1. **Permanent** — la chaîne entière vide → tête → vide → tête, et l'amorçage d'une base neuve.
2. **Temporaire** — un test de données par migration **personnalisée** (celle qui transforme des
   données, pas seulement le schéma), retiré une fois la migration appliquée sur la base de
   référence ; à terme, un jeu de données accroché à la migration elle-même.
3. **Plus tard** — la restauration d'une sauvegarde de la base de référence, qui vérifie la chaîne
   sur des données réelles.

Sur un cas réel, ce tri a divisé par cinq le nombre de tests et par trois la durée du job.

## Seuil indicatif (non bloquant)

Quand l'outillage le fournit, **rapporte le % de couverture sur les lignes modifiées** du diff
(coverlet/`dotnet test --collect`, Vitest `--coverage`). C'est un **signal indicatif**, pas un
gate : un % bas oriente l'attention, il ne fait pas échouer la review à lui seul. À l'inverse, un %
élevé sur des assertions creuses ne vaut rien — la pertinence prime sur le chiffre. Si l'outil de
couverture n'est pas disponible, dis-le (`N/A` dans la matrice) plutôt que d'inventer un chiffre.

## Restitution

Termine par tes **deux lignes** dans la **matrice de couverture** (`shared-review-protocol`), l'une
et l'autre obligatoires :

1. `Tests — couverture des comportements modifiés` · verdict `OK`/`finding`/`N/A`/`non concluant` ·
   preuve sous forme fixe (commande exacte · résultat brut · verdict — ex. suite verte + % sur
   lignes modifiées si dispo, ou `fichier:ligne` du comportement non couvert).
2. `Tests — efficacité (mutations)` · même échelle de verdicts · preuve : **les mutations jouées**,
   une par une — `fichier:ligne`, avant → après, commande, résultat brut (`rouge : <test>` ou
   `verte`). Une suite verte sous mutation rend la ligne `finding`.

**Sur la seconde ligne, un `OK` sans mutation jouée est un `OK` non vérifié.** Il ne s'écrit pas
`OK` : il s'écrit `non concluant`, avec pour motif « raisonnement sur le code des tests, aucune
mutation jouée » et ce qui a empêché de muter — *état revu non commité* en auto-revue d'un arbre
de travail (`shared-review-protocol` — un item revendiqué `OK`
sans commande citée vaut `non concluant`). `N/A` est réservé au périmètre qui n'ajoute ni ne change
aucune branche, et le dit.

Chaque finding porte son **origine** et sa **stack de correction** (`shared-review-protocol`
§ « Format de finding »).

## Red flags (t'arrêter)

- Une branche/condition ajoutée par le diff sans aucun test.
- Une méthode modifiée sans aucun filet de test, non signalée parce que « les lignes touchées sont
  couvertes ».
- Un manque de tests sur du préexistant rapporté au-dessus de `suggestion`, ou creusé au plancher
  complet pendant la passe de signalement.
- Une assertion qui ne peut pas échouer.
- Un `it.only` / `[Skip]` / test commenté laissé dans le diff.
- Un fix de bug sans test de régression — ou un correctif qui retire une limite ou une garde sans
  test qui rougit si on la remet.
- Une branche déclarée couverte parce qu'un test « existe et passe », sans avoir nommé celui qui
  rougirait si on l'inversait.
- Un périmètre qui ajoute ou change des branches, rendu sans la ligne `Tests — efficacité (mutations)`, ou
  avec un `OK` sur cette ligne sans mutation jouée.
- Une mutation jouée dans un worktree partagé, ou un worktree de mutation laissé derrière.
- Une mutation jouée sur un autre état que celui qui est revu : worktree au SHA alors que la
  review porte sur l'arbre de travail non commité.
- Une suite restée verte sous mutation, rapportée sans la mutation ni la sortie brute — ou pas
  rapportée du tout.
- Une suite restée verte sous mutation écartée comme « mutation équivalente » sans démonstration
  écrite, ou une mutation sans effet observable rapportée comme un test manquant.
- Un raisonnement sur le code d'un test présenté comme une vérification.
- Un test cher, sans objet ou en double croisé dans un fichier touché et passé sous silence — ou,
  à l'inverse, un retrait proposé sans coût mesuré.
- Un retrait proposé pour un test qui était le seul à rougir sous une mutation.
