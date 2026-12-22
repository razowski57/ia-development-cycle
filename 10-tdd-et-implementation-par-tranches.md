# TDD et implémentation par tranches

> **À qui s'adresse ce document** : aux développeuses et développeurs (débutants comme confirmés) qui implémentent une user story ou corrigent un bug avec des agents IA ; aux architectes qui valident les plans ; aux PO, BA et managers qui veulent comprendre pourquoi « le test d'abord » devient la règle quand une IA écrit du code.
>
> **Ce que vous saurez après l'avoir lu** : pourquoi le TDD est encore plus important avec une IA ; comment appliquer la loi d'airain et le cycle rouge / vert / refactor avec ses garde-fous ; comment découper une story en tranches verticales ; comment les agents `feature-implement`, `implementer` et les relecteurs se partagent le travail ; comment tracer chaque critère d'acceptation jusqu'à un test ; comment corriger un bug proprement ; quelles preuves exiger avant de dire « fait » ; quels filets locaux installer ; quand on peut déroger au TDD.
>
> **Temps de lecture** : 40 à 50 minutes (10 minutes pour les sections 1 et 2 seules).

## Sommaire

1. [En bref](#1-en-bref)
2. [Pourquoi le TDD compte encore plus avec une IA](#2-pourquoi-le-tdd-compte-encore-plus-avec-une-ia)
3. [La loi d'airain et le cycle rouge, vert, refactor](#3-la-loi-dairain-et-le-cycle-rouge-vert-refactor)
4. [Exemples génériques](#4-exemples-génériques)
5. [Les tranches verticales](#5-les-tranches-verticales)
6. [Le trio feature-implement, implementer et relecteurs](#6-le-trio-feature-implement-implementer-et-relecteurs)
7. [Traçabilité critère, test rouge, tests de couverture](#7-traçabilité-critère-test-rouge-tests-de-couverture)
8. [Corriger un bug](#8-corriger-un-bug)
9. [Rationalisations et signaux d'alarme](#9-rationalisations-et-signaux-dalarme)
10. [Les preuves avant de dire fait](#10-les-preuves-avant-de-dire-fait)
11. [Les filets locaux](#11-les-filets-locaux)
12. [Exceptions au TDD](#12-exceptions-au-tdd)
13. [Un sujet par run](#13-un-sujet-par-run)
14. [Adapter à votre contexte](#14-adapter-à-votre-contexte)
15. [Pour aller plus loin](#15-pour-aller-plus-loin)

---

## 1. En bref

- **TDD** (*Test-Driven Development*, développement piloté par les tests) : on écrit d'abord un test qui **échoue** (rouge), puis le **code minimal** qui le fait passer (vert), puis on **nettoie** sans changer le comportement (refactor). Nous recommandons d'en faire le process **par défaut** de toute équipe qui travaille avec des agents IA (principe **P7**).
- **Loi d'airain** : *pas de code de production sans un test vu rouge d'abord*. Du code écrit avant son test se supprime ; on repart du test.
- Le test doit échouer **pour la bonne raison** : une assertion non satisfaite, pas une erreur de compilation ni une faute de frappe.
- Une user story se découpe en **tranches verticales** : des morceaux livrables, testables et relisibles seuls, dans l'ordre de référence **contrat d'API → domaine → persistance → front**. Une tranche = un ou plusieurs cycles rouge / vert / refactor = un commit.
- Trois rôles se partagent le travail : **`feature-implement`** coordonne (il **ne modifie pas** le code), **`implementer`** exécute **une** tranche validée avec un **contexte frais** (P9), et les relecteurs **`review-back`**, **`review-front`**, **`review-tests`** relisent chaque tranche en **deux passes** — conformité au plan, puis qualité — **sans rien modifier**.
- Chaque **critère d'acceptation** (CA) se traduit d'abord en test rouge. Un CA sans test rouge préalable n'est pas « implémenté », il est « deviné ».
- Un **bug** commence par un **test de reproduction rouge**. Pas de reproduction, pas de correction.
- Avant de dire « fait », on montre des **preuves** au format « commande · résultat brut · verdict » (P11), et la liste explicite de ce qui n'est **pas** couvert.
- Un **hook pre-commit** formate et lint les fichiers stagés ; la passe **`self-review`** relit le diff avant la PR ; la **CI reste la source de vérité** (P14). Aucun de ces filets ne remplace les tests.
- Les agents **ne commitent pas** et n'ouvrent pas la PR : ce sont des gestes humains (P1).
- Les **exceptions** au TDD (prototype jetable, code généré, configuration) existent, mais elles sont **validées par un humain**, jamais décidées seules par un agent (P2).

---

## 2. Pourquoi le TDD compte encore plus avec une IA

Un assistant IA écrit du code **très vite**, et ce code a presque toujours **l'air juste** : il compile, il est bien nommé, il ressemble au reste du projet. C'est précisément le danger. Quatre constats font du test d'abord la règle de sécurité n°1 quand un LLM (*Large Language Model*, le modèle de langage qui anime l'agent) écrit une partie du code.

| Constat | Conséquence sans TDD | Ce que le test d'abord change |
|---|---|---|
| **Un test jamais vu rouge ne prouve rien.** Un test écrit *après* le code peut passer par accident : assertion trop faible, double de test qui renvoie toujours la bonne valeur, branche jamais atteinte. | On croit le comportement couvert alors que le test est incapable d'échouer. | En voyant le test échouer **d'abord**, et pour la **bonne raison**, on sait qu'il détectera une régression. |
| **L'IA produit vite du code plausible.** Elle comble les trous d'une spécification avec ce qui « ressemble » au code voisin. | Des comportements non demandés, ou subtilement différents de la règle métier, passent la relecture parce qu'ils ont l'air cohérents. | Le code n'existe **que** pour faire passer un test : tout ce qu'aucun test n'exige est du code en trop, visible comme tel. |
| **Le test est la spécification exécutable.** Un critère d'acceptation en langue naturelle s'interprète ; un test, non. | L'agent dérive au fil de la session (pistes abandonnées, hypothèses révisées). | Le test rouge **ancre** l'agent : son objectif devient binaire (le test passe ou non) et vérifiable par un humain en quelques lignes. |
| **La relecture humaine ne passe pas à l'échelle.** Un agent produit en une heure ce qu'un humain relit en une journée. | On relit en diagonale, ou on ne relit plus. | Relire **les tests** (ce que le code doit faire) est plus court et plus fiable que relire tout le code généré — et c'est là que se cachent les erreurs de compréhension. |

> **Idée clé** : avec une IA, le coût d'écriture du code tend vers zéro ; le coût de **vérification** devient le goulot. Le TDD déplace la vérification au moment où elle est la moins chère : avant le code, sur une spécification courte et exécutable.

---

## 3. La loi d'airain et le cycle rouge, vert, refactor

### 3.1 La loi d'airain

```text
PAS DE CODE DE PRODUCTION SANS UN TEST QUI ÉCHOUE D'ABORD
```

La règle a un corollaire qui surprend souvent : **si le code a été écrit avant le test, on le supprime et on repart du test**. Pas de « je le garde comme référence », pas de « je l'adapte en écrivant le test ». Un test écrit pour coller à un code existant **épouse l'implémentation** au lieu de la piloter : il teste ce que le code fait, pas ce qu'il devrait faire.

La pression d'instruction (« va vite », « c'est trivial », « juste cette fois ») **ne lève jamais** la loi d'airain. Les seules dérogations sont listées en [section 12](#12-exceptions-au-tdd) et se valident avec un humain.

### 3.2 Le cycle et ses garde-fous

| Phase | Action | Garde-fou |
|---|---|---|
| 🔴 **Rouge** | Écrire **un** test minimal qui décrit **un** comportement voulu. | Le lancer **seul** : il doit **échouer**, et échouer **pour la bonne raison** (voir 3.3). |
| 🟢 **Vert** | Écrire le code **minimal** qui fait passer ce test. | Rien de plus que nécessaire : la généralisation viendra, portée par d'autres tests. Pas de branche « au cas où ». |
| 🔵 **Refactor** | Nettoyer le code **et** le test, en restant vert. | Relancer les tests après chaque retouche ; aucun changement de comportement ; pas de nouveau comportement glissé « au passage ». |

Puis on revient au rouge pour le comportement suivant. **Un cycle = un comportement.**

```mermaid
flowchart LR
    CA["Critère d'acceptation<br/>ou scénario de bug"]:::core
    RED["Rouge<br/>écrire un test<br/>qui échoue"]:::tech
    WHY{"Échoue pour<br/>la bonne raison ?"}:::decision
    GREEN["Vert<br/>code minimal"]:::tech
    REFAC["Refactor<br/>nettoyer, rester vert"]:::tech
    NEXT{"Autre<br/>comportement ?"}:::decision
    DONE["Preuves<br/>suite complète verte,<br/>non-couvert listé"]:::store

    CA --> RED
    RED --> WHY
    WHY -->|"non : corriger le test"| RED
    WHY -->|"oui"| GREEN
    GREEN --> REFAC
    REFAC --> NEXT
    NEXT -->|"oui"| RED
    NEXT -->|"non"| DONE

    classDef actor fill:#fef9c3,stroke:#854d0e,color:#1f2937
    classDef core fill:#dbeafe,stroke:#1e40af,color:#1f2937
    classDef tech fill:#ede9fe,stroke:#6d28d9,color:#1f2937
    classDef store fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef decision fill:#fee2e2,stroke:#991b1b,color:#1f2937
```

**Légende** : bleu = point d'entrée (critère ou bug) ; violet = étape exécutée par l'agent ou l'humain ; rouge = point de contrôle ; vert = résultat livrable (preuves).

### 3.3 Échouer pour la bonne raison

C'est le garde-fou le plus souvent oublié, par les humains comme par les agents.

| Ce que montre la sortie du test | Interprétation | Que faire |
|---|---|---|
| `assertion échouée : attendu NotFound, obtenu Success` | **Bonne raison** : le comportement n'existe pas encore. | Passer au vert. |
| `erreur de compilation : type UpdateCustomerCommand introuvable` | **Mauvaise raison** : le test ne s'exécute même pas. | Créer le squelette minimal (type vide, méthode qui lève « non implémenté ») pour que le test **compile et échoue sur son assertion**, puis relancer. |
| `NullReferenceException` / `TypeError` dans la préparation du test | **Mauvaise raison** : le test est mal monté. | Corriger la préparation (*Arrange*) jusqu'à obtenir un échec d'assertion. |
| Le test passe dès la première exécution | Le test **ne prouve rien** : soit le comportement existe déjà, soit l'assertion ne peut pas échouer. | Vérifier l'assertion ; au besoin, casser volontairement le code de production pour voir le test rougir, puis restaurer. Si le comportement existait déjà, le dire dans le rapport. |

> **Astuce pour les agents** : exigez dans le rapport de l'`implementer` la **ligne d'échec réelle** du rouge (extrait de la sortie), pas la phrase « le test échouait ». C'est la seule preuve que l'ordre test → code a été respecté : en revue, sur un diff final, le test d'abord **n'est pas prouvable a posteriori**.

---

## 4. Exemples génériques

Les exemples suivent le fil rouge du guide : l'entreprise fictive **Exemplia** développe **Atlas**, une application web de gestion (modules **clients**, **catalogue**, **facturation**). La story **PROJ-123** — « Modifier les coordonnées d'un client » — sert de support. Les noms (`UpdateCustomerHandler`, `CustomerId`…) sont illustratifs.

Les exemples sont donnés en **pseudo-code** ou dans **plusieurs langages interchangeables** (C#, TypeScript, Python), sans framework de test nommé : utilisez les attributs, les assertions et les commandes de **votre** outillage.

### 4.1 Test unitaire côté back

**Comportement visé** (CA-123-03, cas d'erreur) : modifier un client qui n'existe pas renvoie une erreur « introuvable » **sans rien sauvegarder**.

**Étape rouge** — le test, avant que le handler ne sache gérer ce cas. Le double de test est **écrit à la main** (un dépôt en mémoire qui compte les sauvegardes) : c'est simple, lisible, et indépendant de toute bibliothèque de simulation.

Pseudo-code :

```text
test "modifier un client inconnu renvoie NotFound sans sauvegarder" (CA-123-03)
  préparer   dépôt ← DépôtClientsEnMémoire(vide)
             handler ← ModifierClientHandler(dépôt)
             commande ← commandeValide(id = nouvelIdClient())
  agir       résultat ← handler.traiter(commande)
  vérifier   résultat.erreur.type = NotFound
             dépôt.nombreDeSauvegardes = 0
```

Le même test en trois langages :

```csharp
// C# — l'attribut de test et les assertions viennent de votre framework
[Test]
public async Task HandleAsync_WhenCustomerNotFound_ReturnsNotFoundWithoutSaving() {
  // Arrange
  var repository = new InMemoryCustomerRepository();
  var handler = new UpdateCustomerHandler(repository);
  var command = UpdateCustomerCommands.Valid(CustomerId.New());

  // Act
  var result = await handler.HandleAsync(command, CancellationToken.None);

  // Assert
  AssertEqual(ErrorType.NotFound, result.Error.Type);
  AssertEqual(0, repository.SaveCount);
}
```

```typescript
// TypeScript — `test` et `assertEqual` : ceux de votre lanceur de tests
test("handle: client inconnu → NotFound, sans sauvegarde (CA-123-03)", async () => {
  // Arrange
  const repository = new InMemoryCustomerRepository();
  const handler = new UpdateCustomerHandler(repository);
  const command = validUpdateCommand({ id: newCustomerId() });

  // Act
  const result = await handler.handle(command);

  // Assert
  assertEqual(result.error?.type, "NotFound");
  assertEqual(repository.saveCount, 0);
});
```

```python
# Python — fonction de test découverte par votre lanceur
def test_handle_when_customer_not_found_returns_not_found_without_saving():
    # Arrange
    repository = InMemoryCustomerRepository()
    handler = UpdateCustomerHandler(repository)
    command = valid_update_command(customer_id=new_customer_id())

    # Act
    result = handler.handle(command)

    # Assert
    assert result.error.type == ErrorType.NOT_FOUND
    assert repository.save_count == 0
```

On lance **uniquement ce test** (filtre par nom) et on lit la sortie : elle doit montrer un **échec d'assertion**.

**Étape vert** — le code minimal : le handler cherche le client et renvoie `NotFound` s'il est absent. Rien d'autre : ni mise à jour des champs, ni validation de l'e-mail. Ces comportements viendront avec **leurs** tests.

**Étape refactor** — par exemple extraire la fabrique `commandeValide(...)` si plusieurs tests en ont besoin. On relance : toujours vert.

**Cycles suivants** — « e-mail et téléphone tous deux vides → erreur de validation, sans sauvegarde » (CA-123-05), puis « commande valide → champs mis à jour et sauvegarde unique » (CA-123-04), puis « commande absente → erreur d'argument ».

Conventions recommandées pour les tests unitaires (à inscrire dans votre skill `back-testing`) :

- structure **AAA** (*Arrange / Act / Assert* : préparer, agir, vérifier), visible par des commentaires ou des lignes vides ;
- nom au format `Méthode_Condition_RésultatAttendu` (ou phrase équivalente dans les langages qui l'autorisent) ;
- **un comportement par test** ; tests paramétrés pour les bornes (0, -1, valeur maximale) ;
- constantes nommées plutôt que valeurs magiques (`DateDeRéférence`, pas `2026-01-01` répété) ;
- le ticket et les CA couverts cités dans l'en-tête de la classe ou du fichier de test (voir [section 7](#7-traçabilité-critère-test-rouge-tests-de-couverture)).

### 4.2 Test de composant côté front

**Comportement visé** (CA-123-02) : dans le formulaire de modification, décocher la case « Actif » bascule immédiatement le badge d'en-tête sur « Inactif », sans attendre l'enregistrement.

Pseudo-code :

```text
test "décocher Actif bascule le badge d'en-tête sur Inactif" (CA-123-02)
  préparer   utilisateur ← simulateurDInteractions()
             afficher FormulaireClient(valeursInitiales = clientActif, àLaSoumission = espion())
  agir       utilisateur.clique(élément(rôle = "case à cocher", nom = "Actif"))
  vérifier   visible(texte = "Inactif")
```

Règles recommandées pour les tests de composants (à inscrire dans votre skill `front-testing`) :

| Règle | Pourquoi |
|---|---|
| Tester le **comportement visible**, pas l'état interne ni le nombre de rendus. | Le test survit aux refactors et décrit ce que voit l'utilisateur. |
| Chercher les éléments **par rôle et par libellé accessible** d'abord ; un identifiant de test en dernier recours. | C'est ainsi qu'un utilisateur — et une technologie d'assistance — trouve l'élément ; le test vérifie l'accessibilité au passage (voir le canon `accessibility-checklist`). |
| Simuler de **vraies interactions** (clic, saisie, clavier), pas des événements bas niveau. | Les interactions réelles déclenchent la même chaîne d'événements que dans le navigateur. |
| Couvrir les **quatre états** : chargement, erreur, vide, succès. | Les états non nominaux sont ceux qu'une IA oublie le plus souvent. |
| Simuler le **réseau** à sa frontière (requêtes interceptées), pas ses propres composants. | On teste l'intégration réelle des composants entre eux. |

Un test qui se contente d'« afficher le composant » sans interaction ni assertion de comportement vérifie seulement que rien ne plante : ce n'est pas un test de comportement.

### 4.3 Test d'intégration avec dépendances réelles conteneurisées

Un **test d'intégration** vérifie qu'une chaîne complète fonctionne (requête HTTP → endpoint → handler → base de données) avec de **vraies dépendances**. Nous recommandons de démarrer ces dépendances (base de données, messagerie asynchrone, fournisseur d'identité de test) dans des **conteneurs éphémères**, le temps des tests : même moteur qu'en production, aucun état partagé entre développeurs, reproductible en CI.

Pseudo-code d'une fixture partagée et d'un test d'endpoint :

```text
fixture partagée "BaseÉphémère"
  avant tous les tests :
    démarrer un conteneur de base de données (image épinglée par version, même moteur qu'en production)
      — ou, si la CI fournit déjà une base : utiliser la chaîne de connexion de la variable d'environnement prévue
    appliquer les migrations du schéma
    démarrer l'application de test branchée sur cette base
  entre deux tests :
    isoler les données (transaction annulée, schéma recréé, ou données préfixées par test)
  après tous les tests :
    arrêter le conteneur

test "PUT /api/customers/{id} avec un id inconnu renvoie 404 Problem Details" (CA-123-03)
  préparer   client ← application.clientAuthentifié(profil = "rédacteur clients")
             idInconnu ← nouvelIdClient()
  agir       réponse ← client.put("/api/customers/" + idInconnu, corps = requêteValide())
  vérifier   réponse.statut = 404
             réponse.typeDeContenu = "application/problem+json"
```

Points d'attention :

- **Même moteur que la production.** Une base « en mémoire » d'un autre moteur masque les différences de collation, de transactions, de contraintes.
- **Image épinglée.** Une version flottante (« dernière ») rend les tests non reproductibles.
- **Profils d'authentification de test** (« lecteur », « rédacteur »…) partagés dans une aide de test, plutôt que des jetons bricolés dans chaque test.
- **Isolation entre tests** : un test ne dépend jamais de l'ordre d'exécution ni des données d'un autre.
- **Coût** : ces tests sont plus lents. On y teste les **coutures** (statuts HTTP, format d'erreur RFC 7807 / *Problem Details*, persistance, migrations), pas toutes les combinaisons métier — celles-ci restent en tests unitaires.

### 4.4 Conventions de test à fixer une fois pour toutes

Les agents appliquent ce qu'on leur écrit. Si vos conventions de test sont dispersées entre un skill, le fichier d'instructions du dépôt et le code existant, ils produiront un mélange. Nous recommandons :

1. d'écrire **une seule** source de conventions par stack (`back-testing`, `front-testing`), versionnée dans le dépôt de doctrine (G1) ;
2. de déclarer dans le **fichier d'instructions du dépôt** (G2) où vivent les aides de test (fixtures, profils, fabriques) et quelles commandes lancer ;
3. en cas de conflit, d'appliquer une règle simple et écrite : *le skill fait foi pour la démarche (ordre test → code), le code existant du dépôt fait foi pour le style* — puis de **corriger la source** qui diverge (P12).

> **Piège fréquent** : le skill décrit un moteur de base de données de test, le dépôt en utilise un autre. Les agents suivent le skill et écrivent des fixtures qui ne compilent pas. Remède : instancier les skills de stack pour **votre** stack, et le signaler dans le fichier d'instructions du dépôt.

---

## 5. Les tranches verticales

### 5.1 Ce qu'est une tranche

Une **tranche** est un morceau d'une user story qui :

1. se **livre** seul : il compile, les tests sont verts, il peut faire l'objet d'un commit ;
2. se **teste** seul : il a ses propres tests, vus rouges puis verts ;
3. se **relit** seul : un relecteur comprend ce qu'il apporte sans lire le reste.

On parle de tranche **verticale** parce qu'on traverse les couches de l'application dans un ordre fixe, plutôt que d'écrire tout le back puis tout le front d'un bloc.

### 5.2 L'ordre de référence

```text
contrat d'API → domaine → persistance → front
```

| Couche | Ce qu'on y fixe | Exemples de tests |
|---|---|---|
| **Contrat d'API** | Forme de la requête et de la réponse, codes HTTP (200, 400, 401, 403, 404…), erreurs au format *Problem Details* (RFC 7807), description OpenAPI. | Tests d'intégration d'endpoint (statuts, corps d'erreur) ; contrat OpenAPI à jour. |
| **Domaine** | Règles métier : entités, objets valeur, commandes, validateurs, handlers. | Tests unitaires. |
| **Persistance** | Dépôt (*repository*), mapping de l'ORM, migration de schéma, historisation. | Tests d'intégration avec une vraie base conteneurisée. |
| **Front** | Client d'API (souvent généré depuis l'OpenAPI), route, page, formulaire, libellés traduits. | Tests de composants (états, interactions, validation). |

Pourquoi le contrat d'abord ? Parce qu'il est la **couture** entre back et front : le figer tôt évite que les deux côtés divergent. Le domaine vient ensuite parce qu'il porte les règles ; la persistance le sert ; le front consomme un contrat déjà stable.

> **Nuance importante** : l'ordre de référence porte d'abord sur les **décisions**. Le contrat est **décidé** avant la première tranche, même s'il est **codé** plus tard. L'ordre de codage peut partir du dépôt si le domaine en dépend, à condition que chaque tranche reste testable seule. Ce choix se valide au moment du plan.

### 5.3 Une tranche, un ou plusieurs cycles

Une tranche n'est pas un test : c'est un **lot cohérent** de comportements, chacun piloté par son propre cycle rouge / vert / refactor. Une bonne tranche :

- couvre **un ou plusieurs CA identifiés** ;
- a une **sortie vérifiable** (une commande et son résultat attendu) ;
- **ne dépend que** des tranches précédentes ;
- tient dans **un commit** — un commit par tranche est la bonne maille (voir [12 — Conventions Git et traçabilité](12-conventions-git-et-tracabilite.md)).

Un **refactor préparatoire** forme sa propre tranche : sa preuve est que les tests existants restent verts, et il fait l'objet d'un commit `refactor` séparé.

### 5.4 Exemple : découper la story PROJ-123 d'Atlas

**Story** : « En tant que rédactrice du service clients, je veux modifier les coordonnées d'un client depuis sa fiche, afin de corriger une erreur sans passer par le support. » Douze CA, dont : tous les champs éditables (CA-123-01), badge Actif/Inactif réactif (CA-123-02), client inconnu → 404 (CA-123-03), enregistrement avec confirmation et delta historisé (CA-123-04), e-mail **ou** téléphone obligatoire (CA-123-05), bouton « Modifier » masqué pour un lecteur (CA-123-12).

**Décisions prises avant la première tranche** (dans le plan) :

- `DEC-1` Contrat : `PUT /api/customers/{id}`, remplacement complet, identifiant dans la route uniquement ; réponses 200, 400, 401, 403, 404 ; **pas de 409** (aucune contrainte d'unicité au niveau client).
- `DEC-2` L'historisation est assurée par le mécanisme transverse existant : aucun code d'historisation à écrire.
- `DEC-3` Pas de migration de schéma (aucune colonne ajoutée).

| # | Tranche | Couche | CA | Sortie vérifiée |
|---|---|---|---|---|
| T1 | Commande, validateur, normalisation des canaux (e-mail, téléphone) | domaine | 05 | tests unitaires du domaine verts |
| T2 | Handler de modification + journalisation | domaine | 03, 04 | tests unitaires du handler verts |
| T3 | Lecture suivie dans le dépôt + sauvegarde | persistance | 04 | test d'intégration base conteneurisée vert |
| T4 | Endpoint `PUT /api/customers/{id}` + description OpenAPI | contrat d'API | 03, 04, 05 | tests d'intégration d'endpoint verts (401, 403, 404, 400, 200) |
| T5 | Régénération du client d'API front | front (code généré) | — | vérification de types du front propre *(exception validée, voir section 12)* |
| T6 | Refactor : schéma de formulaire partagé création / modification | front | — | tests existants de la création toujours verts |
| T7 | Route, page et formulaire de modification, libellés traduits | front | 01, 02, 04 | tests de composants verts |
| T8 | Bouton « Modifier » sur la fiche, masqué en lecture seule | front | 12 | tests de composants verts |

Trois choses à remarquer :

1. **Le contrat est décidé (DEC-1) avant T1**, même s'il est codé en T4. Ici, l'équipe a choisi de coder le domaine d'abord parce que l'endpoint en dépend ; chaque tranche reste testable seule.
2. **Le refactor est isolé** (T6) : sa preuve est que les tests existants restent verts.
3. **Chaque tranche a une sortie vérifiable** : l'agent comme l'humain peuvent dire objectivement « tranche terminée ».

Le gabarit complet est dans [modeles/modele-plan-de-tranches.md](modeles/modele-plan-de-tranches.md).

### 5.5 Découper une story en plusieurs PR

Quand une story est trop grosse pour une seule PR, le découpage en tranches sert aussi à la répartir : par exemple `feat/PROJ-123-api-modification-client` (T1 à T4), puis `feat/PROJ-123-ecran-modification-client` (T5 à T8), la seconde partant de la première une fois fusionnée. Les règles de découpage (intention, dépendance, taille) sont détaillées dans [12 — Conventions Git et traçabilité](12-conventions-git-et-tracabilite.md).

---

## 6. Le trio feature-implement, implementer et relecteurs

### 6.1 Qui fait quoi, avec quels droits

Le principe de fond : **le design et les arbitrages restent chez le coordinateur** (et, en cas de doute, chez l'humain — P2) ; **l'`implementer` exécute une tranche déjà tranchée** ; **les relecteurs jugent sans toucher** (P6). Droits recommandés (voir [04 — Catalogue des agents](04-catalogue-des-agents.md)) :

| Agent | Rôle | Modifie le code | Exécute des commandes | Peut déléguer à |
|---|---|---|---|---|
| `feature-implement` | **Coordinateur** d'une story : vérifie le mono-sujet, découpe en tranches, fait valider le plan, délègue, fait relire, trace les CA, résume. | **non** | sur accord | `implementer`, `review-back`, `review-front`, `review-tests` |
| `bug-fix` | **Coordinateur** d'un correctif : cadre la reproduction, délègue, vérifie, cherche les occurrences sœurs. | **non** | sur accord | `implementer` |
| `implementer` | **Exécutant** d'une tranche planifiée et validée, en TDD strict. Agent caché (invoqué seulement par un coordinateur). | **oui** | sur accord | personne |
| `review-back`, `review-front`, `review-tests` | **Relecteurs** d'une tranche, en deux passes. Agents cachés. | **non** | pour prouver | personne |

« Sur accord » signifie que chaque commande (lancer les tests, le build…) est soumise à la confirmation de l'humain dans le harnais d'agents (G4). « Pour prouver » : le relecteur peut exécuter une commande pour étayer un finding, jamais pour modifier.

Pourquoi un coordinateur qui **ne modifie pas** ? Pour qu'il garde un **contexte propre** : il ne porte que le plan, les briefs et les rapports compacts. Sur une story longue, c'est ce qui l'empêche de dériver.

### 6.2 Le déroulé en séquence

```mermaid
sequenceDiagram
    autonumber
    box rgb(254,249,195) Humain
        actor DEV as Développeuse
    end
    box rgb(237,233,254) Agents
        participant FI as feature-implement (coordinateur)
        participant IMP as implementer (contexte frais)
        participant REV as review-back / front / tests
    end
    box rgb(209,250,229) Artefacts
        participant CODE as Code et tests (arbre de travail)
    end

    DEV->>FI: "Implémente PROJ-123" + rapport de triage validé
    FI->>FI: Vérifie que la demande est mono-sujet
    FI->>DEV: Plan en tranches + table CA → tests rouges prévus
    DEV-->>FI: Validation du plan (point de contrôle)
    loop Pour chaque tranche
        FI->>IMP: Brief : objectif, tests rouges attendus, périmètre, décisions
        IMP->>CODE: Rouge : écrit le test, le voit échouer
        IMP->>CODE: Vert : code minimal
        IMP->>CODE: Refactor : nettoie, reste vert
        IMP-->>FI: Rapport compact (fichiers, tests, preuves, écarts)
        FI->>REV: Passe 1 : conformité au plan (diff de la tranche)
        REV-->>FI: Écarts au plan
        FI->>REV: Passe 2 : qualité (posture corriger)
        REV-->>FI: Findings actionnables
        opt Corrections nécessaires
            FI->>IMP: Corrections à appliquer (nouveau brief)
            IMP->>CODE: Corrige, tests verts
            IMP-->>FI: Rapport compact
        end
    end
    FI->>CODE: Build + suite complète du périmètre (sur accord)
    FI->>DEV: Résumé : tranches, CA couverts / non couverts, dette, commits proposés
    DEV->>DEV: self-review, puis commits et PR (gestes humains)
```

**Légende** : jaune = humain ; violet = agents ; vert = artefact (l'arbre de travail local). Les flèches en pointillé sont des retours (rapport, validation). Seul `implementer` écrit dans le code.

### 6.3 Le brief de l'implementer

L'`implementer` part d'un **contexte frais** (P9) : il ne voit pas la conversation entre l'humain et le coordinateur, seulement le brief de sa tranche. C'est voulu : travailler une tâche en traînant tout l'historique de session fait dériver (pistes abandonnées, hypothèses révisées, conclusions suggérées). Le brief est **sans conclusion attendue** sur la qualité : il dit quoi faire, pas « vérifie que c'est bien ».

Un bon brief contient sept rubriques :

```markdown
## Tranche 2/8 — Handler de modification d'un client (PROJ-123)

**Objectif** : UpdateCustomerHandler applique une UpdateCustomerCommand à un client
chargé en mode suivi, puis sauvegarde une seule fois. L'historisation est assurée par
le mécanisme transverse existant (DEC-2) : rien à écrire.

**Tests rouges attendus** (un cycle chacun, dans cet ordre) :
1. HandleAsync_WhenCustomerNotFound_ReturnsNotFoundWithoutSaving — CA-123-03
2. HandleAsync_WithNoContactChannel_ReturnsValidationWithoutSaving — CA-123-05
3. HandleAsync_WithValidCommand_UpdatesFieldsAndSavesOnce — CA-123-04
4. HandleAsync_WithNullCommand_ThrowsArgumentError

**Périmètre autorisé** :
- modules/clients/application/handlers/UpdateCustomerHandler (nouveau)
- modules/clients/application/logging/ (4 événements de journal décidés en DEC-4)
- tests/clients/application/handlers/UpdateCustomerHandlerTests (nouveau)

**Décisions déjà prises (ne pas rouvrir)** : DEC-1 (pas de 409), DEC-2 (historisation
transverse), patron « charger suivi puis sauvegarder » du module catalogue.

**Hors périmètre** : endpoint (tranche 4), front, toute autre commande du module.

**Vérification attendue** : <commande de test> tests/clients/application → tout vert.

**Rapport attendu** : fichiers touchés, ligne d'échec réelle de chaque rouge, sortie
résumée de la suite, écarts au plan, non-couvert.
```

Les rubriques « décisions déjà prises » et « hors périmètre » sont essentielles : elles empêchent l'agent de **combler un trou de spécification par une invention**.

### 6.4 Le rapport compact

L'`implementer` rend un **rapport compact** : fichiers touchés, tests ajoutés et passants, preuves, écarts au plan. **Pas de copie du code** : le coordinateur orchestre, il n'a pas besoin de relire tout le diff (les relecteurs, eux, le liront).

```markdown
Tranche 2/8 — terminée

- Fichiers : UpdateCustomerHandler (nouveau), CustomerLogMessages (+4 événements),
  UpdateCustomerHandlerTests (nouveau)
- Rouges observés :
  1. « attendu NotFound, obtenu Success »
  2. « attendu Validation, obtenu Success »
  3. « attendu 1 sauvegarde, obtenu 0 »
  4. « attendu ArgumentError, aucune erreur levée »
- Preuve : `<commande de test> tests/clients/application` · « 37 réussis, 0 échec » · ✅
- Build : sans avertissement
- Écarts au plan : aucun
- Non couvert : rien dans le périmètre de la tranche. Le comportement « enregistrer sans
  changement » (CA-123-06) relève de la tranche 7 — signalé.
```

Le coordinateur garde ainsi un contexte léger (plan + rapports), ce qui réduit le coût et le risque de dérive sur une longue story.

### 6.5 Quand l'implementer s'arrête et remonte

L'`implementer` **ne décide pas du design**. Il s'arrête et remonte au coordinateur quand :

| Situation | Exemple |
|---|---|
| Le plan est **ambigu** ou **incohérent**. | Le brief demande un 404, mais le contrat publié annonce un 400 pour le même cas. |
| Une **décision non tranchée** est nécessaire (contrat, comportement métier). | « Enregistrer sans changement : faut-il afficher la confirmation ? » |
| Le test rouge **ne peut pas échouer pour la bonne raison**. | Le comportement existe déjà ; le test passe du premier coup. |
| La tranche exige de **sortir du périmètre**. | Il faudrait modifier un validateur partagé d'un autre module. |
| L'implémentation révèle un **problème de conception**. | Contrat incohérent, frontière de module violée. |

Le coordinateur, lui, **ne renvoie pas l'ambiguïté telle quelle** à l'humain. Il tranche seul s'il s'agit de l'**évident, du réversible et du conforme** aux conventions ; sinon il **demande** (P2), avec options, pour / contre et recommandation — et la question vient **avant** l'action (P3). Il ne contourne jamais un problème de conception en silence.

### 6.6 La relecture en deux passes

Après chaque tranche, le coordinateur dépêche le ou les relecteurs de la stack concernée — `review-back`, `review-front`, et `review-tests` pour la couverture — en **deux passes séparées**, en lecture seule.

| Passe | Question posée | Exemple de constat |
|---|---|---|
| **1 — Conformité au plan** | La tranche fait-elle *ce que le plan demandait*, **ni plus, ni moins** ? | « Le handler renvoie 409 sur un e-mail en double : DEC-1 dit explicitement pas de 409. » |
| **2 — Qualité** | Conventions, bugs, couverture des comportements modifiés (posture *corriger*), sur le plancher des canons (P10). | « La branche "téléphone seul renseigné" n'a pas de test. » |

Pourquoi deux passes séparées ? Parce qu'elles ne regardent pas la même chose : fusionnées, la conformité au plan **se dilue** dans les remarques de style. Les relecteurs reçoivent **uniquement le diff de la tranche** et le plan, pas la session : leur jugement n'est pas biaisé par les hypothèses du coordinateur (P9).

Les corrections repartent vers l'`implementer` **avant** la tranche suivante : une tranche « presque bonne » ne passe pas. Le coordinateur n'interrompt pas l'humain entre deux tranches (« je continue ? ») : seuls une tranche bloquée, une ambiguïté réelle ou la fin du plan justifient un arrêt.

### 6.7 La fin d'une story

Quand toutes les tranches sont faites, `feature-implement` :

1. **trace les CA** (section 7) ;
2. **vérifie** : build et suite complète du périmètre, preuves à l'appui ;
3. **résume** : tranches livrées, CA couverts / non couverts, décisions prises en route, dette relevée ;
4. **propose un découpage en commits atomiques** (un par tranche), messages au format de [12 — Conventions Git et traçabilité](12-conventions-git-et-tracabilite.md) ;
5. passe la main à **`self-review`**.

Il ne commite pas et n'ouvre pas la PR (P1).

### 6.8 Un seul éditeur à la fois

L'invariant à protéger n'est pas « le coordinateur édite » ou « l'exécutant édite », mais : **un seul acteur modifie le code à un moment donné, et les relecteurs ne modifient jamais**. Les éditeurs sont l'`implementer` pendant l'implémentation et `self-review` avant la PR ; ce sont eux qui appliquent les findings des relecteurs.

> **Piège fréquent** : un skill de méthode dit « le coordinateur implémente », alors que les permissions de l'agent coordinateur lui interdisent de modifier. Ce sont les **permissions** qui s'appliquent, pas le texte. Réalignez le texte par une PR sur le dépôt de doctrine (G1) — n'éditez pas une copie locale.

---

## 7. Traçabilité critère, test rouge, tests de couverture

### 7.1 Le principe

Chaque critère d'acceptation se trace dans **deux colonnes distinctes**, parce qu'elles répondent à deux questions différentes :

- **Test rouge pilote** : *quel test a fait naître ce comportement ?* C'est la preuve que le CA a été implémenté en TDD.
- **Tests de couverture** : *quels tests le protègent aujourd'hui ?* Souvent plusieurs, à plusieurs niveaux (unitaire, intégration, composant), y compris les cas d'erreur et les bornes.

Un critère non couvert **se dit explicitement**, avec la raison. Jamais de troncature silencieuse.

### 7.2 Modèle de tableau

| CA | Énoncé (résumé) | Test rouge pilote | Tests de couverture | Statut |
|---|---|---|---|---|
| CA-123-03 | Client inconnu → 404 | `HandleAsync_WhenCustomerNotFound_ReturnsNotFoundWithoutSaving` | `Put_WithUnknownId_Returns404ProblemDetails` | ✅ couvert |
| CA-123-04 | Confirmation → enregistrement → delta historisé → retour à la fiche | `HandleAsync_WithValidCommand_UpdatesFieldsAndSavesOnce` | `Put_AsWriter_ChangingEmail_Returns200AndPersists` ; `Put_ChangingOneField_HistorisesOnlyThatDelta` ; test de composant « confirmation puis envoi » | ✅ couvert |
| CA-123-05 | E-mail **ou** téléphone obligatoire | `Validate_WithNoContactChannel_ReturnsChannelRequired` | `Put_RemovingAllChannels_Returns400` ; schéma de formulaire partagé | ✅ couvert |
| CA-123-06 | Enregistrer sans changement : aucun delta | `Put_WithNoChange_DoesNotHistorise` | — | ⚠️ écart à faire acter par la PO : message informatif au lieu de la confirmation |
| CA-123-12 | « Modifier » masqué pour un lecteur | test de composant « absent pour un lecteur » | « présent pour une rédactrice » | ✅ couvert |

### 7.3 Rendre la chaîne cherchable

Nous recommandons de rendre la traçabilité **cherchable par une simple recherche texte** :

- les **plans** tiennent la table CA → tranches → tests prévus ;
- les **tests** citent le ticket et les CA dans l'en-tête de la classe ou du fichier (« PROJ-123, CA-123-03/04 ») et, si utile, dans un commentaire de cas ;
- les **commits** citent le ticket (`Refs: PROJ-123`) et, en réponse à une revue, le finding fermé (`Corrige: P1-BACK-2`) — voir [12 — Conventions Git et traçabilité](12-conventions-git-et-tracabilite.md) ;
- la **description de PR** reprend la table CA → tests.

Des mois plus tard, « quel test garantit CA-123-05 ? » se résout par une recherche de `CA-123-05` dans le dépôt.

### 7.4 Ce que la couverture vérifie vraiment

Le canon `test-coverage-checklist` fixe le **plancher** vérifié par `review-tests` (P10) :

- [ ] chaque branche modifiée a un test (les deux côtés d'une condition) ;
- [ ] chaque méthode modifiée a un filet sur son comportement **entier** — qui modifie une méthode en endosse l'état ;
- [ ] cas d'erreur et bornes couverts ;
- [ ] assertions capables d'échouer (pas de tautologie) ;
- [ ] aucun test désactivé ou commenté sans raison écrite ;
- [ ] tout correctif de bug a un test qui échouait **avant** lui.

Le pourcentage de couverture des lignes modifiées est un **signal indicatif**, pas un objectif : un seuil élevé atteint par des assertions faibles ne protège rien. Détails dans [09 — Revue de code assistée](09-revue-de-code-assistee.md).

---

## 8. Corriger un bug

### 8.1 La démarche

Le bug arrive par un ticket, préparé par **`ticket-triage`** en lecture seule (P4) : reformulation, localisation dans le code, scénario de reproduction probable, causes candidates avec un niveau de confiance, plan. **L'humain valide ce plan** avant de passer la main à `bug-fix` (gabarit : [modeles/modele-rapport-de-triage.md](modeles/modele-rapport-de-triage.md)).

Puis `bug-fix` :

1. **Cadre la reproduction** : décrit le test rouge qui doit capturer le bug (scénario, données, assertion attendue). **Si le bug n'est pas reproductible, il s'arrête et le dit** : corriger sans reproduction, c'est deviner.
2. **Délègue le correctif à l'`implementer`** : celui-ci écrit le test, le voit **rouge à cause du bug**, applique le **correctif minimal au plus près de la cause**, refactore.
3. **Vérifie l'absence de régression** : build et tests du périmètre touché.
4. **Cherche les occurrences sœurs** : le même motif fautif existe-t-il ailleurs ? Il les **signale**, sans les faire corriger hors plan.
5. **Résume** : cause confirmée, correctif appliqué, test ajouté, occurrences sœurs, proposition de mise à jour du ticket (jamais envoyée par l'agent, P1). Puis `self-review`.

### 8.2 Les règles qui évitent les dérapages

| Règle | Pourquoi |
|---|---|
| **Un correctif = ce bug, rien d'autre.** | Un correctif révisable et annulable seul vaut mieux qu'un lot. Une feature ou un autre bug « au passage » part sur une autre branche et une autre PR (P8). |
| **Pas de refactor opportuniste.** | Les améliorations repérées vont dans le résumé, pas dans le diff : sinon le vrai changement se noie, et un retour arrière emporterait autre chose. |
| **Changement de comportement non prévu → on demande.** | Si le correctif exige de modifier un comportement que le plan ne couvre pas, c'est une décision humaine (P2). |
| **Le test de régression échouait avant le correctif.** | Sinon rien ne garantit qu'il détectera le retour du bug. |
| **Le test reproduit le symptôme, pas l'hypothèse.** | Un test qui vérifie « la garde nulle est présente » teste la solution supposée ; un test qui vérifie « filtre vidé → liste complète » teste le comportement attendu. |

### 8.3 Exemple

> **Ticket PROJ-130** : « La recherche de clients échoue quand le filtre "segment" est vidé. »
> **Rapport de triage** : reproduction probable — appeler la recherche avec un segment nul ; cause candidate (confiance moyenne) — le filtre est appliqué sans garde sur la valeur nulle.

**1. Test de reproduction rouge** — on décrit le comportement **attendu** (un filtre vide ne filtre pas) :

```text
test "recherche avec filtre segment vidé renvoie la page non filtrée" (PROJ-130)
  préparer   base ← trois clients, deux segments différents
             requête ← rechercheClients(segment = vide)
  agir       résultat ← handler.traiter(requête)
  vérifier   résultat.succès
             résultat.éléments.taille = 3
```

On le lance : il échoue **avec l'erreur décrite dans le ticket**. C'est la bonne raison : le test reproduit le bug. S'il passait, la cause candidate serait fausse : on s'arrête et on revient au diagnostic.

**2. Correctif minimal** — la garde manquante, à l'endroit de la cause. Pas de réécriture de la construction des filtres, même si elle paraît perfectible.

**3. Vert, puis suite du périmètre** — le test passe, la suite du module aussi.

**4. Occurrences sœurs** — recherche du même motif dans les autres recherches. Résultat signalé : « même construction dans la recherche du catalogue, sans garde — non corrigé (hors plan) ; ticket à créer ? ».

**5. Commits proposés** à l'humain — le test seul d'abord si l'équipe veut garder la trace de la reproduction, puis le correctif :

```text
fix(clients): ignore le filtre segment vidé dans la recherche

Le filtre était appliqué sans garde sur la valeur nulle : vider le champ
faisait échouer la requête au lieu de rendre la liste complète.

Refs: PROJ-130
```

---

## 9. Rationalisations et signaux d'alarme

### 9.1 Les rationalisations courantes

Une **rationalisation** est une bonne raison apparente de ne pas suivre la règle. Les agents, comme les humains, en produisent sous pression. Écrivez-les dans votre skill `tdd` : quand un agent ou une personne s'entend formuler l'une d'elles, il s'arrête.

| Excuse | Réfutation |
|---|---|
| « J'écris le code d'abord, je teste après. » | Le test « après » ne voit jamais le rouge ; il peut passer par accident. Et « après » glisse vers « jamais ». Supprimer le code, repartir du test. |
| « C'est trop simple pour mériter un test. » | Le simple d'aujourd'hui est la régression de demain. Coût : quelques lignes. |
| « Je sais déjà ce que le code doit faire. » | Alors écrivez-le en test : le rouge est immédiat. Le test **est** la spécification. |
| « Le TDD me ralentit. » | Ce qui limite la vitesse n'est pas la frappe mais la fréquence du retour d'information. Cycle court = moins de débogage à l'aveugle. |
| « J'écrirai tous les tests à la fin. » | Ils épouseront l'implémentation : ils testeront ce que le code fait, pas ce qu'il devrait faire. |
| « Ce cas d'erreur est trivial, je teste le nominal. » | Les bugs vivent dans les branches non testées. Chaque erreur levée se teste. |
| « Je teste que le composant s'affiche, ça suffit. » | Un rendu sans interaction ni assertion de comportement vérifie seulement que rien ne plante. Chargement, erreur et vide sont obligatoires. |
| « Je saute le TDD juste cette fois, l'humain est pressé. » | C'est une rationalisation. Les seules exceptions sont en section 12 et **se confirment avec l'humain** avant d'agir. |

### 9.2 Les signaux d'alarme

S'arrêter et corriger si l'on constate, dans son propre travail ou dans un rapport d'agent :

- [ ] du code de production écrit **sans test rouge en cours**, ou écrit avant le test puis « adapté » au lieu d'être supprimé ;
- [ ] un test **vert du premier coup**, ou rouge pour une **mauvaise raison** (compilation, préparation cassée) ;
- [ ] **plusieurs comportements** écrits avant de revenir aux tests ;
- [ ] une assertion qui ne peut pas échouer ; une condition métier dont **un seul chemin** est couvert ; un composant dont seul le **succès** est testé ;
- [ ] un test focalisé (« seulement celui-ci »), ignoré ou commenté laissé dans le diff ;
- [ ] un rapport d'`implementer` qui affirme « rouge puis vert » **sans** ligne d'échec réelle ;
- [ ] côté orchestration : un `implementer` qui reçoit tout l'historique de session, ou les deux passes de relecture **fusionnées** en une ;
- [ ] un coordinateur qui **modifie** lui-même le code.

---

## 10. Les preuves avant de dire fait

Agent comme humain, on ne conclut pas sans pouvoir affirmer, **preuves à l'appui** (P11) :

1. **Chaque comportement livré a été vu rouge puis vert**, dans cet ordre (lignes d'échec citées).
2. Le code de production n'existe **que** pour faire passer un test : pas de branche non testée.
3. **La suite complète du périmètre passe** : commande lancée, sortie lue — pas « ça devrait passer ».
4. **Build sans avertissement** (nous recommandons de traiter les avertissements comme des erreurs dans les projets de production).
5. Côté front : chaque état de rendu (chargement, erreur, vide, succès) a son test ; au moins une interaction réelle est simulée.
6. **Lint et vérification de types** propres.
7. **Ce qui n'est pas couvert est listé**, avec la raison.
8. Pour un plan : chaque tranche implémentée, relue (conformité **puis** qualité) et verte ; les écarts au plan assumés en route sont listés.

Format de preuve recommandé (« commande · résultat brut · verdict ») :

| Commande | Résultat brut (extrait) | Verdict |
|---|---|---|
| `<tests unitaires> tests/clients/application` | `37 réussis, 0 échec, 0 ignoré` | ✅ |
| `<tests d'intégration> tests/clients/api --filtre UpdateCustomer` | `9 réussis, 0 échec` | ✅ |
| `<tests front> modules/clients` | `24 réussis, 0 échec` | ✅ |
| `<lint> && <vérification de types>` | `0 erreur, 0 avertissement` | ✅ |
| `<build> --avertissements-en-erreurs` | `Build réussi` | ✅ |

Une preuve qui n'a pas pu être obtenue s'écrit **« à vérifier »**, avec la raison (outil absent, base indisponible), jamais comme un succès.

> **À déclarer dans le fichier d'instructions du dépôt** (G2) : les commandes exactes de test (un test, un projet, tout), de lint, de vérification de types et de build. Un agent qui doit deviner les commandes en invente.

---

## 11. Les filets locaux

Le TDD garantit le comportement. Deux filets locaux s'ajoutent **avant** que le code ne parte en PR : un hook git pour le **format** et le **lint**, puis une passe `self-review` sur le **diff**. Au-dessus des deux, la **CI** tranche.

### 11.1 Le hook pre-commit recommandé

Un **hook git** est un script que git exécute automatiquement à un moment donné ; le hook *pre-commit* s'exécute juste avant chaque commit. Nous recommandons un hook **court, rapide et prévisible**, dont le seul but est de **garder vert le stage de lint de la CI**.

**Ce qu'il fait** — uniquement sur les fichiers **stagés** (ajoutés au prochain commit) :

| Étape | Action |
|---|---|
| 1. Lister | Fichiers ajoutés, copiés ou modifiés du commit en cours (`git diff --cached --name-only --diff-filter=ACM`). |
| 2. Formater | Lancer le formateur de chaque langage sur ces fichiers, **par lots** (par exemple 100 fichiers) pour ne pas dépasser la longueur maximale d'une ligne de commande lors d'un merge qui stage des centaines de fichiers. |
| 3. Linter | Lancer le linter avec correction automatique et **zéro avertissement toléré**, avec la même configuration que la CI. |
| 4. Réindexer | Ré-ajouter au commit les fichiers modifiés par le formateur. |

**Ce qu'il ne fait pas** : il ne lance **pas** les tests (trop lent, ce serait contourné), ne compile pas l'ensemble, ne remplace pas la CI. Le contrôle des messages de commit relève d'un autre hook (*commit-msg*), décrit dans [12 — Conventions Git et traçabilité](12-conventions-git-et-tracabilite.md).

**Dégradation propre** (P15) — le hook ne doit pas bloquer un poste incomplet :

| Situation | Comportement recommandé |
|---|---|
| Outil absent (formateur ou linter non installé) | Message explicite (« formateur introuvable — format non vérifié, la CI le fera »), **commit autorisé**. |
| Outil présent mais dans un état **incohérent** (dépendances périmées, greffon de lint manquant) | **Commit refusé**, avec le remède exact (« réinstallez les dépendances du front, puis recommencez »). Sinon le linter planterait sur un module manquant et donnerait un faux vert. |
| Aucun fichier concerné | Sortie immédiate, sans coût. |
| Fichier **partiellement stagé** | Avertir : réindexer après formatage embarquerait aussi les parties non stagées. Au choix de l'équipe : refuser, ou formater sans réindexer. |

Squelette en shell POSIX (à adapter : remplacez `<formateur>` et `<linter>` par vos outils) :

```sh
#!/bin/sh
# pre-commit — format + lint des fichiers stagés. La CI reste la source de vérité.
fichiers=$(git diff --cached --name-only --diff-filter=ACM)
[ -z "$fichiers" ] && exit 0

if command -v <formateur> >/dev/null 2>&1; then
  printf '%s\n' "$fichiers" | grep -E '\.(ext1|ext2)$' | xargs -r -n 100 <formateur> --ecrire
else
  echo "pre-commit : formateur introuvable — format non vérifié (la CI le fera)"
fi

if command -v <linter> >/dev/null 2>&1; then
  if ! <linter> --verifier-installation >/dev/null 2>&1; then
    echo "pre-commit : dépendances du linter périmées — réinstallez-les puis recommencez"
    exit 1
  fi
  printf '%s\n' "$fichiers" | grep -E '\.(ext3|ext4)$' | xargs -r -n 100 <linter> --corriger --zero-avertissement || exit 1
else
  echo "pre-commit : linter introuvable — lint non vérifié (la CI le fera)"
fi

printf '%s\n' "$fichiers" | xargs -r -n 100 git add --
```

**Activation** : git ne lit un hook versionné que si `core.hooksPath` pointe sur son dossier. Nous recommandons de versionner les hooks dans le dépôt (par exemple `tools/git-hooks/`) et d'**automatiser l'activation** dans le script d'installation du poste ou la première commande de build — silencieuse, non bloquante, désactivée en CI, avec une option pour s'en passer. Activation manuelle :

```sh
git config core.hooksPath tools/git-hooks
```

**Limite à documenter** : si le hook lint les fichiers d'une façon légèrement différente de la CI (par exemple un seul programme d'analyse pour tout le front au lieu d'un par sous-projet), une règle peut, rarement, donner un verdict différent. **Le verdict de la CI fait foi** (P14).

Comme les agents ne commitent pas (P1), c'est toujours l'humain qui déclenche le hook ; le reformatage entre dans le commit en cours.

### 11.2 La passe self-review avant la PR

`self-review` est la **passe de correction** avant la PR ; contrairement aux relecteurs, elle **modifie**. Elle :

1. relit le diff de la branche **y compris l'arbre de travail non commité** (et le signale en tête de son résumé) ;
2. délègue à `review-back`, `review-front`, `review-tests` en posture *corriger* ;
3. **applique elle-même** les corrections sur le périmètre du diff — les findings sur du code préexistant partent en « dette relevée » ;
4. relance build, tests et lint ;
5. résume : corrigé · à décider · dette relevée · ce qui relève de la revue formelle · matrice de couverture.

Garde-fous : jamais de changement de comportement métier sans l'accord de l'humain ; une correction qui casse les tests est annulée et remontée « à décider » ; un diff multi-sujets donne lieu à une proposition de scission ; elle n'ouvre pas la PR. Détails dans [09 — Revue de code assistée](09-revue-de-code-assistee.md).

### 11.3 La CI reste la source de vérité

Le hook et `self-review` réduisent les allers-retours ; ils ne prouvent rien de définitif. **Seule la CI** (P14) exécute la suite complète dans un environnement neutre, avec les dépendances réelles conteneurisées, et bloque la fusion si elle est rouge. Un hook contourné (option « sans vérification ») ou un poste mal configuré ne doit jamais pouvoir faire entrer du code non conforme : la CI rejoue **tous** les contrôles du hook.

---

## 12. Exceptions au TDD

Le TDD s'applique **toujours** aux nouvelles fonctionnalités, aux user stories, aux corrections de bugs, aux refactors (le filet existant protège) et à tout changement de comportement. Trois exceptions sont possibles, **toujours confirmées par un humain, jamais décidées seules par un agent** (P2) :

| Exception | Exemple | Ce qui reste exigé |
|---|---|---|
| **Prototype jetable** | Un essai d'une heure pour évaluer une bibliothèque, sur une branche qui ne sera pas fusionnée. | Le dire explicitement. Ne **jamais** reprendre ce code tel quel : on le réécrit en TDD. |
| **Code généré** | Le client d'API front régénéré depuis l'OpenAPI (tranche T5 de PROJ-123). | Une vérification adaptée (compilation, vérification de types). Le code **qui consomme** le code généré reste en TDD. |
| **Fichiers de configuration** | Valeurs de déploiement, paramètres d'application, définition de pipeline. | La validation propre au fichier (rendu, lint, schéma). Tout comportement applicatif qui en dépend reste testé. |

Pour un agent, la procédure est celle de P2 et P3 : il **pose la question avant d'agir**, avec options et recommandation. Exemple :

> « La tranche T5 est du code généré. Options : A) la vérifier par la vérification de types du front, sans test dédié (rapide, suffisant pour du code généré) ; B) ajouter un test de contrat sur le client généré (plus sûr, mais duplique la génération). Je recommande A. D'accord ? »

« Je l'ai fait, valide quand même » n'est pas une question. Avec un **mandat d'autonomie** explicite, l'agent peut trancher ce type d'exception, mais il l'inscrit dans son **journal des choix**.

---

## 13. Un sujet par run

Avant même de planifier, `feature-implement` vérifie que la demande est **mono-sujet** (P8). Sinon, il **propose de séparer** en branches et PR distinctes et **attend l'arbitrage** de l'humain. `bug-fix` applique la même règle (« un correctif = ce bug, rien d'autre ») et `self-review` la revérifie sur le diff final.

Pourquoi c'est encore plus important avec des agents :

- une session qui mélange deux sujets **pollue le contexte** de l'agent : les hypothèses de l'un contaminent l'autre ;
- un diff multi-sujets est plus long à relire, plus difficile à annuler, et brouille la traçabilité ticket → commit ;
- le découpage coûte une phrase au départ, un re-découpage à l'arrivée.

Règles de découpage (intention, dépendance, taille, exception de l'indissociable) : [12 — Conventions Git et traçabilité](12-conventions-git-et-tracabilite.md).

---

## 14. Adapter à votre contexte

| Situation | Ce qui change | Recommandation |
|---|---|---|
| **Code legacy sans tests** | Impossible d'écrire un test rouge pour un comportement qu'on ne comprend pas encore, et dangereux de modifier sans filet. | Écrire d'abord des **tests de caractérisation** : ils figent le comportement **actuel** (même s'il paraît faux), vus verts, puis vus rouges en cassant volontairement le code. Ensuite seulement, TDD classique pour le changement demandé. Un comportement actuel jugé faux se signale, il ne se corrige pas en silence. |
| **Front très visuel** (mise en page, animations) | Le rendu exact se teste mal par assertions de comportement. | TDD pour le comportement (états, interactions, accessibilité) ; **comparaison d'images** ou relecture visuelle humaine pour le pixel, déclarée comme telle dans la PR. |
| **Data, ML, analytique** | Les résultats sont statistiques, pas exacts. | Tester les **transformations** de façon déterministe (petits jeux de données construits) ; pour les modèles, tester des **propriétés** (bornes, invariants, monotonie) et des **seuils** de qualité sur un jeu de référence versionné. |
| **Infrastructure et déploiement** | Pas de « code de production » au sens applicatif. | Exception « configuration » : rendu des manifests, lint, validation de schéma en CI ; voir les agents `ci-change` et `ops-change`. |
| **Équipe qui découvre le TDD** | Le cycle paraît lent au début. | Commencer par les **corrections de bugs** (test de reproduction obligatoire), puis étendre aux stories. Binômer sur les premiers plans de tranches. |
| **Petite équipe, petite story** | Le trio complet peut sembler lourd. | Garder le plan de tranches et les deux passes de relecture ; une story d'une seule tranche peut se faire sans coordinateur, mais jamais sans test rouge. |

**Décisions à prendre** :

| Décision | Options | Recommandation |
|---|---|---|
| **Granularité des commits de bug** | A) un commit « test » puis un commit « fix » · B) un seul commit « fix » avec son test | B par défaut (le commit reste vert et annulable seul) ; A si l'équipe veut tracer la reproduction — mais le commit de test, rouge, ne doit pas casser la CI de la branche principale (à fusionner ensemble). |
| **Où vit le plan de tranches** | A) dans le ticket · B) dans `docs/analysis/` du dépôt · C) dans la description de PR | B pour les stories conséquentes (versionné, relu, cherchable) ; C suffit pour une story de deux ou trois tranches. |
| **Seuil de couverture en CI** | A) aucun · B) seuil global · C) seuil sur les lignes modifiées | C, en **signal** plutôt qu'en blocage au départ ; le plancher de `review-tests` reste la vraie garantie. |
| **Bloquer ou non le commit sur le lint** | A) correction automatique seulement · B) échec si un avertissement subsiste | B, avec la même configuration que la CI, sinon le stage de lint de la CI rougit après coup. |

---

## 15. Pour aller plus loin

**Dans ce guide**

- [01 — Vision et principes](01-vision-et-principes.md) — les principes P1 à P15 et G1 à G6.
- [02 — Lexique](02-lexique.md) — TDD, tranche, CA, finding, posture, double de test…
- [04 — Catalogue des agents](04-catalogue-des-agents.md) — `feature-implement`, `implementer`, `bug-fix`, `self-review`, `ticket-triage`, `review-*`.
- [05 — Catalogue des skills](05-catalogue-des-skills.md) — `tdd`, `subagent-driven-development`, `back-testing`, `front-testing`, `test-coverage-checklist`.
- [06 — Cycle de vie d'un ticket avec l'IA](06-cycle-de-vie-d-un-ticket-avec-l-ia.md) — où se place l'implémentation dans le flux complet.
- [07 — Guide pratique du développeur](07-guide-pratique-du-developpeur.md) et [08 — Bibliothèque de prompts](08-bibliotheque-de-prompts.md) — lancer `feature-implement` ou `bug-fix`.
- [09 — Revue de code assistée](09-revue-de-code-assistee.md) — la revue formelle après la PR.
- [12 — Conventions Git et traçabilité](12-conventions-git-et-tracabilite.md) — un commit par tranche, `Corrige:`, découpage des PR.
- [15 — Mise en place technique](15-mise-en-place-technique.md) — installer les hooks et le fichier d'instructions du dépôt.
- [16 — FAQ et dépannage](16-faq-et-depannage.md) — hook bloqué, dépendances périmées, test vert du premier coup.
- [17 — Limites, risques et anti-patterns](17-limites-risques-et-anti-patterns.md) — dérives connues des agents.

**Modèles**

- [Plan de tranches](modeles/modele-plan-de-tranches.md)
- [Rapport de triage](modeles/modele-rapport-de-triage.md)
- [Description de PR](modeles/modele-description-pr.md)
- [Fichier d'instructions du dépôt](modeles/modele-fichier-instructions-depot.md)
