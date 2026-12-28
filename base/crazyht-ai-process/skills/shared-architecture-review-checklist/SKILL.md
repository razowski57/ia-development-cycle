---
name: shared-architecture-review-checklist
description: Plancher de review d'architecture — socle immuable (responsabilité, duplication, couplage, abstractions qui fuient, extension, cohérence) et familles contextuelles activées par le profil du dépôt (DDD, couches, slices, CQRS, messagerie, multi-tenant). Utilise ce skill pour reviewer la dimension architecture d'un diff, d'une PR ou d'un dépôt, et pour restituer le rapport. Se déclenche pour « review d'architecture », « SOLID », « SRP », « DRY », « domaine anémique », « DDD », « couplage », « god class », « audit d'architecture ».
---

# Plancher de review d'architecture

Skill de checklist — le **plancher** de la dimension architecture. Il comble un trou du process
partagé : [`shared-review-protocol`](../shared-review-protocol/SKILL.md) exige un plancher
déterministe par dimension — chaque item parcouru et restitué, qu'il déclenche un finding ou non —
et chaque dimension a sa checklist… **sauf l'architecture**. C'est le pire endroit où avoir ce trou :
c'est la seule dimension dont les défauts ne sont attrapés par aucun outil. Un domaine anémique
compile, passe les tests et satisfait les analyzers.

Le **quoi écrire** reste dans les skills d'écriture du dépôt : ce skill porte le **quoi chercher** et
le **comment restituer**. La restitution vit dans [`references/report-format.md`](references/report-format.md)
— elle est obligatoire.

## Cette dimension ne se review jamais seule

L'architecture est une dimension parmi d'autres, et l'architecte répond aussi de la qualité du code.
Une review d'architecture rendue seule laisse croire que le périmètre a été jugé alors que la
correctness, les tests, la sécurité et les coutures ne l'ont pas été. **Le point d'entrée est le
coordinateur `architect-review`**, qui délègue toutes les dimensions que le périmètre touche et
consolide leurs matrices — jamais ce worker invoqué directement.

## Le principe qui gouverne tout le reste

**Certaines règles valent partout, d'autres seulement si le dépôt a fait le choix qu'elles
supposent.** Reprocher un « domaine anémique » à une application CRUD assumée n'est pas un faux
positif accidentel : c'est un faux positif **par construction**. Vérifier des règles CQRS dans un
dépôt sans CQRS produit du bruit qui décrédibilise tout le rapport.

D'où deux ensembles : un **socle** appliqué systématiquement, et des **familles contextuelles**
activées par le profil du périmètre.

## Étape 0 — établir le profil, avant toute lecture de finding

Le profil est la **prémisse du rapport entier**. S'il est faux, tout ce qui suit est faux. Il se
détermine dans cet ordre :

1. **Déclaré** — ADR, documentation d'architecture, `AGENTS.md`/`CLAUDE.md`, mémoire d'équipe. Ce
   que le dépôt dit de lui-même l'emporte.
2. **Observé** — signaux citables dans l'arborescence et le code (voir les familles ci-dessous).
3. **Inféré** — en dernier recours, et alors marqué comme tel avec son niveau de confiance.

Trois règles :

- **Un signal se cite.** « Projets `*.Domains` / `*.Applications` / `*.Infrastructure`, dépendances
  dirigées vers le centre » est un signal ; « ça ressemble à du DDD » n'en est pas un.
- **Déclaré ≠ observé est un finding en soi.** L'architecture réelle a dérivé de celle qui est
  écrite : c'est la forme la plus coûteuse d'érosion, et personne ne la voit sans la chercher.
- **Le profil vaut par périmètre**, pas par dépôt. Un monorepo peut porter un back en DDD et un
  outil d'administration en CRUD assumé, et les deux ont raison.

Le profil, les familles activées et **celles écartées avec leur motif** figurent en tête du rapport.
Sans cette liste, le lecteur ne peut plus distinguer « vérifié, rien à signaler » de « jamais
regardé ».

## Socle — appliqué partout, sans condition

Six familles. Elles ne supposent aucun choix d'architecture : elles valent dès qu'il y a des
fonctions et des modules. Chacune produit une ligne dans la matrice de couverture ; les motifs
listés sont un catalogue à consulter, pas des lignes à restituer une à une.

> **Le principe est ici, l'échelle décide qui le rapporte.** Le critère : *ce finding survit-il en
> ne regardant qu'un seul fichier ?* Si oui, il appartient à la checklist de la stack
> (`shared-dotnet-review-checklist`, `shared-react-review-checklist`), qui porte les signaux
> idiomatiques — et le coordinateur déduplique. S'il faut voir deux modules pour le constater, il
> est ici. Sans ce critère, la même classe trop chargée est rapportée deux fois.

### S1. Responsabilité

SRP, et ses deux symptômes observables : **divergent change** (un module modifié pour des raisons
sans rapport entre elles) et **shotgun surgery** (une seule raison qui force des modifications
éparpillées). God object. Cherche le « et » dans la description d'une classe ou d'un projet :
« autorisation **et** journal d'accès ».

*Pas un finding* : une classe longue mais cohérente. La longueur n'est pas le critère, le nombre de
raisons de changer l'est.

### S2. Duplication et abstraction

**DRY au sens connaissance, pas au sens texte.** Le défaut est qu'un même fait soit encodé à deux
endroits qui peuvent diverger : une forme d'identifiant recopiée en littéral alors qu'un type la
produit, une règle métier réécrite dans deux handlers, une constante de protocole dupliquée de part
et d'autre d'une frontière. Le signal de gravité est **ce qui se passe quand les deux copies
divergent**.

Et son revers, aussi coûteux : **généralisation prématurée**. Abstraction à implémentation unique
créée « pour les tests », point d'extension que personne n'utilise, paramètre de configuration
jamais changé. La règle de trois arbitre : deux occurrences ne justifient pas encore une abstraction.

*Pas un finding* : deux morceaux de code qui se ressemblent sans porter la même connaissance. Les
factoriser est un dégât, pas une correction.

### S3. Couplage et dépendances

Cycles entre modules ou paquets — ils rendent le découpage fictif. Couplage efférent qui déborde
(une classe qui connaît la moitié du dépôt). **Loi de Déméter** : les chaînes `a.b.c.d` qui font
fuir la structure interne. **Intimité inappropriée** : deux modules qui se connaissent trop pour
pouvoir évoluer séparément. **Couplage temporel** : il faut appeler A avant B et rien ne l'impose.

### S4. Abstractions qui fuient

Un port dont la signature trahit son implémentation — `IQueryable` qui s'échappe d'un repository,
un type de la couche technique dans un contrat de domaine, une exception d'une couche basse qui
traverse sans être traduite. Modèle d'erreur incohérent : deux façons de signaler l'échec dans le
même chemin.

### S5. Extension et substitution

Le O, le L et le I de SOLID. **Ouvert/fermé** : une variante nouvelle s'ajoute-t-elle ou force-t-elle
à modifier l'existant — un `switch` sur un type qui grandit à chaque feature est le signal.
**Liskov** : une implémentation qui lève `NotSupportedException`, ou qui rend `null` là où le
contrat promet une valeur. **Ségrégation** : un port large dont les tests doivent simuler des
membres qu'ils n'appellent jamais.

### S6. Cohérence des motifs

Le même problème résolu de deux façons différentes. Ce n'est pas un bug : c'est le début d'une
divergence qui coûtera bien plus cher à uniformiser dans six mois qu'aujourd'hui. Inclut l'écart
entre l'architecture **déclarée** et l'architecture **observée** relevé à l'étape 0.

Distingue toujours **violation** (une frontière est franchie — majeur ou bloquant) et **érosion**
(une dérive s'installe — mineur ou suggestion).

## Familles contextuelles — activées par le profil

Chacune n'est parcourue **que si son signal d'activation est présent**. Une famille non activée est
restituée `N/A` avec son motif — jamais omise.

### C1. Domaine riche (DDD tactique)

*Activation* : entités porteuses de comportement, value objects, événements de domaine, ou une
documentation qui revendique le DDD.

Domaine anémique — entités réduites à des sacs de propriétés, règles dans les handlers.
**Tell-don't-ask** : demander ses données à un objet pour décider à sa place. Invariant sans
domicile : une règle vérifiée par le premier appelant qui y pense. Obsession du primitif là où le
dépôt a des value objects.

*Pas un finding* : une entité qui n'a **aucune règle** à porter. Table de correspondance, ligne
d'audit, projection de lecture. La question n'est jamais « cette entité a-t-elle des méthodes ? »
mais « **existe-t-il une règle, et où vit-elle ?** ».

### C2. Agrégats et contextes (DDD stratégique)

*Activation* : racines d'agrégat identifiables, bounded contexts nommés, repositories par racine.

L'agrégat est-il la frontière transactionnelle ? Référence à un autre agrégat par identifiant et non
par objet. Repository par racine et non par table. Dérive du langage ubiquitaire — **le même mot
qui désigne deux choses** est le signal le plus fréquent et le moins spectaculaire.

### C3. Architecture en couches (Clean, hexagonale, en oignon)

*Activation* : couches nommées, règle de dépendance déclarée, ports et adaptateurs.

Direction des dépendances : une couche interne qui référence une couche externe. Domaine qui porte
un attribut de sérialisation, de mapping ou de transport. Socle générique qui consomme un module
produit — l'inversion la plus coûteuse, elle transforme une brique réutilisable en dépendance du
produit.

### C4. Découpage vertical (slices, features)

*Activation* : dossiers par fonctionnalité plutôt que par couche technique.

Le code neuf est-il dans le bon slice, ou « là où c'était pratique » ? Un type utilisé par un seul
slice mais logé dans le partagé (généralisation prématurée), ou utilisé par trois et dupliqué dans
chacun (généralisation manquante). Un slice qui en consomme un autre directement.

### C5. Séparation commande/requête

*Activation* : types `Command`/`Query` distincts, médiateur, ou modèles de lecture séparés.

Une commande qui rend des données au-delà de l'identifiant créé. Une requête qui écrit. De la
logique métier dans un handler d'infrastructure. **CQS** au niveau méthode : une méthode qui change
l'état **et** rend une valeur.

### C6. Messagerie et événementiel

*Activation* : bus, outbox, consommateurs, événements d'intégration.

Idempotence du consommateur — que se passe-t-il si le message arrive deux fois ? Atomicité entre
l'écriture et la publication. Compatibilité du contrat d'événement : un consommateur déployé avant
le producteur, et l'inverse. Confusion entre événement de domaine et événement d'intégration.

### C7. Multi-tenant

*Activation* : entités porteuses d'un identifiant de tenant, filtrage par tenant, isolation déclarée.

Une écriture ou une lecture qui échappe au filtre. Un tenant nommé par une donnée cliente plutôt que
par le contexte de la requête. Une entité de tenant référencée depuis une entité globale.

> Recouvre partiellement `shared-security-checklist` : traite ici la **structure** de l'isolation,
> laisse-lui l'**exploitabilité**, et déduplique avec elle plutôt que de rapporter deux fois.

### C8. Modules front

*Activation* : monorepo, paquets internes, frontières déclarées entre applications et librairies.

Dépendances entre paquets, cycles, placement composant/hook/état, un composant d'application qui
devrait être en librairie ou l'inverse.

## Calibrage — dis aussi où c'est bien tenu

Le rapport comporte une section **« où le principe est tenu »**, avec deux ou trois exemples précis.
Ce n'est pas de la politesse : c'est ce qui permet au lecteur de juger si la review sait faire la
différence, et ça donne la référence de ce qui est considéré comme bon **dans ce dépôt**. Une revue
qui ne trouve que des griefs est une revue qu'on cesse de lire.

## Zones grises

Un constat qui appelle une **décision** et non une correction ne va pas dans les findings : il va
dans une section « zones grises », avec les options et leur coût. C'est le cas d'un pattern du dépôt
lui-même qui serait discutable : la review le signale, elle ne le tranche pas.

## Red flags de la review elle-même

- Un profil affirmé sans signal cité, ou un rapport sans la liste des familles écartées.
- Une famille contextuelle appliquée alors que son signal d'activation est absent — c'est ainsi
  qu'on reproche du DDD à une application CRUD.
- « Viole le SRP » sans le scénario qui montre ce que ça coûte : le principe est une étiquette,
  jamais l'argument.
- Une duplication signalée sans dire ce qui se passe **quand les deux copies divergent**.
- Aucune section de calibrage, ou aucune zone grise sur un périmètre non trivial : signe d'une
  lecture qui a cherché des griefs plutôt que compris une conception.
