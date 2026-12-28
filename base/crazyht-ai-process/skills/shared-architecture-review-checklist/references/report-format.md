# Restitution d'une review — un corps, quatre projections

Un rapport de review sert deux lecteurs qui veulent l'inverse : un humain veut peu de texte, en
prose, pour **décider** ; un LLM veut beaucoup de structure, sans ambiguïté, pour **agir**. Le
compromis moyen ne sert personne. La sortie est donc **en couches** — le lecteur descend et s'arrête
quand il en sait assez — et le **contrat de mise en œuvre voyage là où sera le correcteur au moment
d'agir**, pas là où est le lecteur au moment de décider.

Ce contenu est générique : il a vocation à rejoindre `shared-review-protocol` côté
`Crazyht/ai-process`.

## Où va quoi, selon la destination

| Usage | Qui décide | Qui corrige, et où | Arbitrage (options, Pour/Contre) | Mise en œuvre |
|---|---|---|---|---|
| **Auto-revue** avant PR | l'auteur, en 30 s | un LLM, dans la minute | rapport | **fichier de correction** séparé |
| **Review de PR/MR** | le reviewer | un dev ou un agent, lot par lot | post résumé | **post de lot** (thread) |
| **Audit — avec ticketing** | l'architecte | inconnu, dans des semaines | rapport | **dans chaque ticket** |
| **Audit — sans ticketing** | l'architecte | inconnu, dans des mois | rapport | **dans le rapport**, qui est persisté |

Le **corps du finding est unique** — fait, conséquence, options, retenu, mise en œuvre. Seule sa
projection change. Un contenu déplacé ne diverge pas ; un contenu dupliqué, si.

## Le squelette du rapport

```
0. État revu          Le SHA, et d'où il vient. Une ligne, avant tout le reste.
1. Profil             Les patterns reconnus, avec leurs preuves. La prémisse du rapport.
2. Verdict            Bandeau : 2-3 lignes de prose — mergeable ou non, et ce qui bloque —
                      puis le tableau des compteurs sévérité × section.
3. Ce qui compte      Prose, groupée par CAUSE et non par fichier. 3 à 5 points.
4. Findings           Un INDEX (table ID · sévérité · titre · ancrage · origine · stack),
                      puis un bloc par sujet, identifiants stables (DIM-n), en TROIS SECTIONS :
                      In-scope (origine périmètre) · Out-scope (préexistant + externe,
                      dette relevée) · Transverse (comportements communs à toute l'application :
                      socle partagé, contrats entre stacks).
                      Dans chaque section, tri par sévérité décroissante, puis par ancrage.
                      Chaque finding est auto-portant (extrait de code minimal inclus).
5. Zones grises       Ce qui appelle une décision, pas une correction — décisions à rouvrir comprises.
6. Où c'est bien tenu Deux ou trois exemples précis — le calibrage.
7. Annexes            Glossaire des agents · Règles appliquées et écartées · Doctrine consultée
                      · Matrice · Constats écartés (maintenus · réintégrés) · Non couvert
                      · Drafts de tickets (dette relevée)
```

### Le verdict se prononce sur ce que le changement introduit

La décision de merge suit `shared-review-protocol` § « Routage, décision de merge, aggravation » :
**seul un `bloquant` d'origine `périmètre` bloque — plus l'exception sécurité**, qui bloque même sur
du préexistant. Le verdict le dit dans ces termes : « mergeable, 2 bloquants préexistants hors
sécurité relevés (tickets proposés en annexe) » n'est pas « mergeable » tout court, et « bloqué par
un préexistant sécurité » nomme l'exception qui le justifie — sans elle, l'auteur croit qu'on lui
reproche un défaut qu'il n'a pas écrit.

**Sa forme est un bandeau : la prose décide, le tableau chiffre.** La prose reste obligatoire — elle
dit la décision, ce qui la porte et ce qui n'arrivera pas ; le tableau des compteurs
sévérité × section donne l'ampleur d'un coup d'œil, avec la paire pastille + mot de l'échelle
canonique (🔴 bloquant · 🟠 majeur · 🟡 mineur · ⚪ suggestion — la couleur ne remplace jamais le
mot) :

> **⛔ Non mergeable** — SEC-1 (la recherche concatène l'entrée utilisateur) bloque ; ARCH-2 et
> BACK-3 se corrigent dans la PR. Le reste est de la dette relevée, tickets proposés en annexe —
> rien d'exploitable côté préexistant.
>
> | | 🔴 bloquant | 🟠 majeur | 🟡 mineur | ⚪ suggestion |
> |---|---|---|---|---|
> | In-scope | **1** | 2 | 3 | 1 |
> | Out-scope | — | 1 | 2 | 4 |
> | Transverse | — | 1 | — | — |

Un rapport mergeable ouvre sur « **✅ Mergeable** » avec la même exigence de précision (« mergeable,
2 bloquants préexistants hors sécurité relevés » reste la forme correcte).

### Trois sections, triées par sévérité — et des findings auto-portants

La section Findings suit `shared-review-protocol` § « Le rapport final : trois sections, puis la
sévérité » : **In-scope** (origine `périmètre`), **Out-scope** (`préexistant` + `externe`, la dette
relevée et ses drafts de tickets), **Transverse** (comportements communs à toute l'application —
socle partagé type `core-ui`/`common`, contrats entre stacks — quelle que soit leur origine :
transverse l'emporte, l'origine reste écrite dans le bloc ; une convergence multi-dimensions n'y va
pas d'office, c'est le sujet partagé qui classe). Dans chaque
section, les blocs se suivent par **sévérité décroissante**, puis par ancrage. Un lecteur pressé lit
In-scope et s'arrête ; un finding rangé dans la mauvaise section est un finding que son destinataire
ne lira pas.

Et chaque bloc est **auto-portant** : fait, scénario, chaîne de conséquence, **extrait de code
minimal** des lignes incriminées — le lecteur comprend et juge sans ouvrir un fichier ni mener
d'investigation. L'extrait complète l'ancrage `fichier:ligne`, il ne le remplace pas.

**La section s'ouvre sur un index**, dans l'ordre exact des blocs — le lecteur scanne, choisit, et
descend ; c'est aussi la vue de tri pour décider quoi transformer en ticket ou en commentaire :

> | ID | Sévérité | Titre | Où | Origine | Stack |
> |---|---|---|---|---|---|
> | SEC-1 | 🔴 bloquant | La recherche concatène l'entrée utilisateur | `SearchService.cs:42` | périmètre | back |
> | ARCH-2 | 🟠 majeur | Le domaine référence l'infrastructure | `Order.cs:12` | périmètre | back |

**Les blocs restent la source de vérité** : l'index se dérive d'eux, jamais l'inverse. Un index qui
diverge des blocs — un ID absent, une sévérité différente — est un rapport à reprendre.

### Le glossaire des agents — qui parle, sous quel angle

Le lecteur d'un rapport n'est pas censé connaître la famille review : `SEC-3` est un code tant que
personne ne dit qui l'a produit. L'annexe **Glossaire des agents** liste les agents engagés sur
**cette** review — une ligne par agent lancé, qu'il ait remonté des findings ou non : le préfixe,
l'agent, ce qu'il vérifie, et l'**axe de calibrage** qui explique comment lire ses sévérités :

> | Préfixe | Agent | Ce qu'il vérifie | Sévérité calibrée par |
> |---|---|---|---|
> | SEC | `review-security` | Auth, secrets, injection, OWASP, dépendances | exploitabilité |
> | BACK | `review-back` | Correctness du back .NET — qualité, bugs, tests | conventions des skills dotnet |
> | INT | `review-integration` | Les coutures — contrats HTTP, messages, claims, migrations | rupture de contrat |

L'axe de calibrage n'est pas décoratif : il dit pourquoi un `mineur` sécurité peut peser moins qu'un
`majeur` intégration sur le même ancrage (`shared-review-protocol` § « Échelle de sévérité »). Un
agent sans finding figure au glossaire comme les autres — « `review-front` était là et n'a rien
signalé » est une information ; ce qu'il a réellement couvert se lit dans la matrice. Le glossaire
liste les agents de **cette** review, pas le catalogue de la famille : un agent non lancé n'y a pas
sa place.

### L'état revu se déclare, il ne se devine pas

Un rapport sans SHA n'est pas rejouable : personne ne peut savoir sur quoi il portait, ni si les
findings tiennent encore. Une ligne suffit, et elle dit aussi **d'où vient** l'état — c'est là que se
voit la différence entre une review de ce que l'équipe partage et une review de l'arbre de travail
de son auteur (`shared-review-protocol` § « Sur quel état porte la review ») :

> **État revu** — `origin/feat/facturation` à `9e5f81f`, récupéré le 2026-08-03. Base `main` à
> `71d3df0`. *3 fichiers modifiés localement ne sont pas dans ce périmètre.*

En local assumé, la ligne le dit franchement — « arbre de travail local sur `9e5f81f`, 4 fichiers non
commités » — plutôt qu'un SHA seul, qui laisserait croire à un état partagé.

### Le profil vient en tête, jamais en annexe

Les règles d'architecture sont **contextuelles** : une bonne part n'a de sens que si le dépôt a fait
le choix qu'elles supposent. Le profil qui décide lesquelles s'appliquent est donc la **prémisse du
document entier** — s'il est faux, tout ce qui suit est faux. C'est le « ce qui invaliderait ce
choix » d'un finding, appliqué au rapport.

Deux lignes suffisent en tête, la liste complète va en annexe :

> **Profil** — architecture en couches (projets `*.Domains`/`*.Applications`/`*.Infrastructure`),
> séparation commande/requête (médiateur, types `Command`), DDD tactique (value objects, événements
> de domaine), multi-tenant (`TenantEntity`, RLS). **Écartés** : messagerie, modules front.
> *Si l'un de ces choix est faux, dites-le : la liste des règles appliquées et écartées est en annexe,
> et les findings correspondants tombent.*

L'annexe porte le détail — famille par famille, `appliquée` avec son signal cité, ou `écartée` avec
son motif. Sans cette liste, le lecteur ne peut plus distinguer **« vérifié, rien à signaler »** de
**« jamais regardé »**, et c'est précisément la distinction dont un architecte a besoin pour décider
s'il fait confiance au rapport.

Trois règles portent la lisibilité, et elles comptent plus que la mise en forme :

- **Grouper par cause.** Douze entités anémiques, c'est **un** point en synthèse, pas douze lignes.
- **Le principe est une étiquette, jamais l'argument.** L'argument est le scénario : tel état
  incohérent devient atteignable, par tel chemin.
- **L'humain doit pouvoir s'arrêter après la section 2.** Si elle ne suffit pas à décider, elle est
  mal écrite.

## Comment s'écrit la couche haute

Le verdict et la synthèse ne racontent pas **comment le code échoue** : ils disent **ce qui arrive à
quelqu'un**. Le mécanisme — structure de données, comparaison, contrainte, appel manquant — descend
dans le bloc de finding, c'est sa place. Quatre règles, éprouvées sur une revue réelle où la
première version de cette section demandait de la concentration pour être comprise :

1. **Un paragraphe, une conséquence.** Il s'ouvre par la phrase qui suffit si on ne lit qu'elle,
   en gras, et se ferme par le renvoi au bloc (`(A1)`).
2. **Aucun paragraphe ne dépend du précédent.** S'il faut retenir la phrase d'avant pour comprendre
   la suivante, coupe : ce sont deux idées, ou une idée mal posée.
3. **Jamais deux vocabulaires dans une phrase sans pont.** « Le type de sujet détermine quelle
   colonne est remplie » mélange le métier et le stockage en six mots et n'explique ni l'un ni
   l'autre — elle suppose la forme de la table déjà connue. Nomme d'abord la réalité métier, le
   stockage ensuite, et accepte trois lignes plutôt que six mots incompréhensibles.
4. **Dis aussi ce qui n'arrivera pas.** « Aucun des deux n'est exploitable » évite au lecteur de se
   demander s'il doit interrompre sa journée. Une synthèse qui n'écarte rien laisse tout ouvert.

Le test : quelqu'un qui n'a pas lu le code doit pouvoir, après cette seule section, dire ce qui se
passe et décider s'il faut agir. S'il doit descendre dans les blocs pour ça, la couche haute est à
refaire — pas le détail.

## L'anatomie d'un bloc de finding

```
### 🔴 DIM-1 — <titre en langage naturel, sans jargon> (bloquant · périmètre)

**Où** `fichier:ligne` (+ autres sites) · **Axe** <item du plancher>
**Origine** `périmètre` / `préexistant` / `externe` (preuve : diff, `git blame`) · **Stack** `front` / `back` / `plateforme` / `transverse`

**Le fait.** Une phrase vérifiable, sans jugement.

**Extrait.** Les quelques lignes incriminées, en bloc de code — le minimum qui montre le défaut.

**Pourquoi ça compte.** La conséquence concrète, en scénario. Jamais le principe seul.

**Coût / gain.** Ce que la correction engage · ce qu'elle protège concrètement. Coût élevé pour un
gain faible : nommer l'issue proposée — accepter et tracer, sortir des lots de correction, ou ticket transverse
(`shared-review-protocol` § « État parfait, état acceptable »). La sévérité ne bouge pas.

**Options**
  1 — <nom>
      Ce que ça change : …
      Pour : …   Contre : …   Coût : …
  2 — <nom>  (idem)
  3 — Ne rien faire, dette écrite  (idem)

**Retenu** — option N, et la phrase qui tranche contre les autres.

**Mise en œuvre**
  - Fichiers : …
  - Invariant à préserver : …
  - Ne pas toucher : …
  - Tests : …
  - Ce qui invaliderait ce choix : …
```

### Les règles qui empêchent le format de mentir

- **Le titre du bloc porte la paire pastille + sévérité, et l'origine.** C'est ce qui se voit en
  scannant le rapport ou une table des matières ; la ligne méta ne répète pas la gravité, elle garde
  ce que le titre ne dit pas — l'ancrage, l'axe, la **preuve** de l'origine, la stack.
- **Pour/Contre entiers, y compris pour l'option retenue.** Une option sans « Contre » est un homme
  de paille : le rapport est à reprendre.
- **« Ne rien faire » est listée dès qu'elle est défendable**, avec son coût. Un finding
  d'architecture n'est pas un ordre.
- **Les options ne sont obligatoires que si la correction est structurante** (≥ majeur, ou plusieurs
  designs plausibles). Pour un mineur à correction évidente, une ligne `Correction :` suffit — sinon
  le format produit le pavé qu'il cherche à éviter.
- **Un doute reste un doute.** Marqué `à vérifier`, avec la méthode de confirmation et ce qui
  manque. Si le finding repose sur un invariant déduit et non spécifié, dis-le **avant** le plan.
- **Sur une divergence code ↔ écrit, « corriger l'écrit » est une option à part entière**, listée
  avec ses Pour/Contre au même titre que les corrections de code. Une spec peut être périmée, et
  n'offrir que des options qui modifient le code revient à demander une régression au nom d'un
  document que plus personne ne défend. La review rend le désaccord visible et outillé ; elle ne
  tranche pas — trancher appartient à qui détient l'écrit.

### Une décision déjà prise ne redevient pas un défaut

Ce qui contredit un arbitrage écrit du dépôt ne descend pas en findings : cela va en **zones
grises**, et se lit comme une proposition de rouvrir, pas comme une faute
(`shared-review-protocol` § « Ce que le dépôt a déjà tranché »). La forme porte trois choses — la
décision citée, ce qui a changé depuis, et ce que coûterait de la maintenir :

> **Z1 · Le découpage par couche technique** — tranché par
> `docs/adr/0004-decoupage-par-couche.md` (2025-11-14), au
> motif que l'équipe était alors répartie par spécialité. Deux slices livrées depuis touchent
> systématiquement les quatre couches. **Ce n'est pas un finding** : la décision tient tant qu'elle
> n'est pas rouverte. Ce qui a changé depuis vaut peut-être un réexamen — il appartient à
> l'architecte, pas à la review.

Et l'annexe **Doctrine consultée** dit ce qui a été ouvert, **famille par famille** — décisions,
spécifications, conventions, ticket : sources trouvées, écrits cités, et le cas échéant « aucune
source joignable ». Le détail par famille n'est pas de la bureaucratie : « doctrine consultée » sans
plus de précision masque le cas le plus fréquent, celui où les ADR ont été lus et **les specs
jamais ouvertes**. Sans cette annexe, le lecteur ne peut pas distinguer un rapport confronté à la
doctrine d'un rapport qui ne l'a jamais ouverte — la même distinction que porte la matrice de
couverture pour le code.

### Les constats écartés ont leur annexe

L'annexe **Constats écartés** liste ce que les workers ont envisagé puis abandonné, en deux
groupes : **maintenus** — la justification a tenu aux trois questions de la consolidation, une
ligne chacun — et **réintégrés** — la justification est tombée, le constat est revenu dans les
findings sous son `DIM-n`, et l'annexe y renvoie. Sans elle, le tri des workers reste invisible :
le lecteur ne sait pas ce qui a été vu et laissé de côté (`shared-review-protocol` § « Un constat
écarté se justifie, et la consolidation conteste la justification »). « Aucun constat écarté »
s'écrit aussi.

## Les quatre projections

### Auto-revue — rapport + fichier de correction

Le rapport garde verdict, synthèse, findings, arbitrage. La mise en œuvre part dans un fichier
séparé, destiné au LLM qui corrigera dans la foulée.

Le fichier de correction :

- porte en tête le **head SHA** sur lequel il a été calculé, et **n'est pas commité** — appliqué à un
  autre état il devient dangereux, pas seulement périmé. Le scratchpad de session est son domicile ;
- ordonne les items quand une correction en prépare une autre, sinon chacun doit être applicable et
  annulable seul — même exigence que les commits atomiques ;
- porte pour chaque item **les options écartées, en une ligne chacune**. Pas pour délibérer : pour
  poser des barrières. Sans elles, un modèle qui trouve « mieux » en chemin dérive vers l'option
  qu'on venait d'écarter.

```
## A1 — <titre>   (head 9e5f81f)
Retenu : <option> — <raison en une phrase>
Écarté, ne pas y revenir : <option> (<raison>) · <option> (<raison>)
Fichiers · Invariant · Ne pas toucher · Tests · Ce qui invaliderait
```

### Review de PR/MR — un post résumé, un post par lot

La conversation sur la PR suit `shared-pr-review-flow`. Le **post résumé** est le rapport publié
tel quel — verdict, synthèse, index, findings détaillés et arbitrage — marqué informatif : aucune
action n'y est attendue, et les **contrats de mise en œuvre n'y figurent pas**. Chaque **post de
lot** (un thread séparé, traitable et résolvable seul) porte ses findings — chacun avec sa
**description**, un résumé en quelques lignes pour un humain —, la solution retenue et le contrat
de mise en œuvre consolidé du lot, les options écartées en une ligne, et l'attente du footer
`Corrige: <DIM-n>` sur les commits (`shared-review-protocol` § « Le contrat de mise en œuvre ») :
le tracking finding ↔ fix montre quels commits ferment quels findings, et ce qui reste sans commit.
La re-review, elle, relit le diff en entier.

Un finding `périmètre`, hors aggravation, dont l'issue proposée n'est pas la correction et dont
l'auteur est le destinataire ne va pas dans un lot de correction : il est publié dans le lot
**« à la décision de l'auteur »**, avec sa description, l'issue proposée et son contrat. L'auteur
y répond par une correction tracée ou par l'issue retenue, avec sa raison
(`shared-pr-review-flow` § « Composer les lots : l'agent propose, l'architecte tranche »).

Un finding **sans ancrage** `fichier:ligne` — les plus structurants en architecture : « le même
besoin est résolu de trois façons » — entre dans un lot comme les autres : un lot ne dépend pas du
diff, et c'est précisément ce qui évite que ces findings perdent leur plan d'action.

Les findings `préexistant` ne font pas de lot : ils vont dans la section **Out-scope** du rapport
(la dette relevée), chacun doublé d'un **draft de ticket prêt à créer** — titre, corps portant
l'arbitrage et la mise en œuvre, et l'étape « re-vérifier que le finding tient encore à HEAD »
comme pour tout ticket d'audit. **La première ligne du corps de tout ticket issu d'une review est
le marqueur de raffinement** :

> ⚠️ À raffiner avant d'entrer au backlog — ticket généré depuis une review : re-vérifier le
> finding à HEAD, estimer, préciser le périmètre.

Un ticket généré n'est pas un ticket prêt : sans ce marqueur en tête, il entre au backlog comme
s'il avait été trié et estimé, et c'est la crédibilité du dispositif qui paie la première
correction lancée sur un finding devenu caduc.

**La recherche de doublons se fait au moment du go, pas avant.** Les drafts se proposent sans
interroger le backlog ; c'est la **création** qui vérifie — au go du lecteur, avant chaque ticket,
chercher l'existant (`jira_search` : label `ai-finding`, mots du titre, ancrage) :

- ticket existant à **périmètre identique** → pas de création : le draft se résout en **référence
  au ticket existant**, citée dans le rapport ;
- ticket existant à **périmètre différent** → création, et les deux tickets se **référencent
  mutuellement** (lien Jira, ou référence croisée dans les corps) — une analyse ultérieure doit
  pouvoir les considérer **en lot** ;
- chaque création dit **la recherche effectuée et son résultat** — auditable comme le reste ; un
  ticketing injoignable se déclare, et la création est reportée plutôt que faite en aveugle. Les drafts sont **soumis à validation : rien n'est créé dans le
ticketing sans le go explicite du lecteur**. Un `externe` devient une ligne « à adresser à qui
détient le composant », avec le destinataire pressenti.

### Audit avec ticketing — l'architecte choisit la granularité

L'agent **propose** la granularité avec ses contreparties et **ne tranche pas** : c'est une décision
d'organisation du travail, pas un détail de restitution.

| Granularité | Pour | Contre |
|---|---|---|
| **Un ticket par finding** | traçabilité exacte, chaque ticket se ferme seul, estimation fine | prolifération ; des findings de même cause traités séparément donc incohéremment |
| **Par axe** (tous les « domaine anémique » ensemble) | une seule décision de conception par ticket, cohérence garantie | traverse plusieurs domaines et plusieurs relecteurs, dur à estimer et à fermer partiellement |
| **Par domaine métier / slice** | épouse la propriété du code, diff contenu, mergeable seul | la même cause est retraitée N fois, avec le risque de divergence entre slices — ce que l'audit dénonçait |
| **Par lot** (axe × slice) | petit **et** cohérent | nombre de tickets = axes × slices, et impose un ticket « décision » préalable pour l'arbitrage transverse |

Quelle que soit la granularité, chaque ticket porte **l'arbitrage et la mise en œuvre** : il sera
exécuté des semaines plus tard, sans le rapport sous les yeux. Sa **première ligne est le marqueur
de raffinement** (« ⚠️ À raffiner avant d'entrer au backlog… » — même forme qu'en review de PR/MR),
et sa création passe par la **recherche de doublons au moment du go** (même règle qu'en review de
PR/MR : périmètre identique → référence à l'existant, périmètre différent → création référencée
mutuellement pour traitement en lot).
Et parce que le code aura bougé, il commence par une étape explicite : **re-vérifier que le finding
tient encore à HEAD** — c'est la différence avec le plan d'auto-revue, qui est jetable, là où un
ticket doit survivre à la dérive.

### Audit sans ticketing — le rapport est l'artefact durable

Le rapport est persisté dans la documentation du projet — un dossier du dépôt ou un espace
Confluence. Il est alors **auto-portant** : arbitrage et mise en œuvre ensemble, puisqu'il n'y a pas
de second artefact.

Il porte un tableau « Informations » en tête (dépôt, date, périmètre) et **le SHA analysé annoncé
dès l'introduction** : sans lui, on ne sait pas de quel état le rapport parle. Le fichier est nommé
par sa date et son sujet, pour qu'une série d'audits se lise dans l'ordre.

Une exigence supplémentaire, sans quoi un rapport persisté pourrit en silence : **une colonne de
statut par finding**, tenue à jour — `ouvert` / `traité (<commit>)` / `assumé (<raison>)` /
`caduc (<pourquoi>)`. Un rapport archivé sans statut devient de l'archéologie, et personne ne sait
plus ce qui a été fait.
