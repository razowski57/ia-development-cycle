---
name: c4-diagram
description: Diagrammes d'architecture selon le modèle C4 de Simon Brown (Context → Container → Component), un diagramme par niveau, en C4-PlantUML. Rendu sans Java local (Docker plantuml/plantuml, Kroki ou MCP Kroki). Utilise ce skill pour représenter une architecture logicielle (systèmes, conteneurs, composants, frontières). Se déclenche pour "C4", "diagramme d'architecture", "architecture", "Context/Container/Component", "PlantUML", "Kroki", "Boundary".
---

# C4 Diagram — Architecture en C4-PlantUML

Skill pour produire des diagrammes d'**architecture** selon le modèle **C4 de Simon Brown**.
Principe directeur : **un diagramme par niveau** (Context, Container, Component). On ne met
**jamais** les trois niveaux dans un seul graphe — c'est exactement ce qui rend les diagrammes
d'archi illisibles.

## Quand C4 vs un flowchart mermaid

| Besoin | Outil |
|--------|-------|
| Structure statique : systèmes, conteneurs, composants, frontières, dépendances | **C4** (ce skill) |
| Flux dynamique : processus, pipeline, séquence d'étapes, machine à états | **mermaid** (`mermaid-diagram`) |

Règle : **archi = C4 ; flux/process = mermaid**. Si la question est « qui parle à qui et avec
quoi », c'est C4. Si c'est « dans quel ordre ça se passe », c'est mermaid (flowchart/sequence).

## Format de sortie : C4-PlantUML

On écrit du **C4-PlantUML** : on inclut la macro du niveau puis on déclare les éléments.

```plantuml
@startuml
!include https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master/C4_Container.puml

Person(user, "Gestionnaire de campagnes", "Utilisateur interne")

System_Boundary(campaigns, "Service Campagnes") {
  Container(spa, "SPA React", "React", "Interface de gestion des campagnes")
  Container(api, "API Campagnes", ".NET 10, vertical slices CQRS/DDD", "Expose les commandes/queries")
  ContainerDb(db, "SQL Server", "SQL Server", "Stocke les campagnes")
}

System_Ext(keycloak, "Keycloak", "Authentification / OIDC")
System_Ext(rabbit, "RabbitMQ", "Bus de messages")

Rel(user, spa, "Gère les campagnes via", "HTTPS")
Rel(spa, api, "Lit/écrit les campagnes via", "HTTP/JSON, token OIDC")
Rel(spa, keycloak, "S'authentifie via", "OIDC")
Rel(api, db, "Lit/écrit les campagnes via", "EF Core / TDS")
Rel(api, rabbit, "Publie les événements de campagne via", "AMQP")
@enduml
```

Macros par niveau : `!include … C4_Context.puml` / `C4_Container.puml` / `C4_Component.puml`.
Éléments : `Person`, `System`, `System_Ext`, `Container`, `ContainerDb`, `Component`, `Rel`,
`System_Boundary`, `Enterprise_Boundary`.

## Les niveaux : quoi montrer / ne pas montrer

| Niveau | Macro | Montre | Ne montre PAS | Quand |
|--------|-------|--------|---------------|-------|
| **Context** | `C4_Context` | Le système (1 boîte) + personnes + systèmes externes (Keycloak, RabbitMQ vus de loin) | L'intérieur du système | Cadrage, public non technique |
| **Container** | `C4_Container` | Les unités déployables : SPA, API, base, broker, services externes | Le code interne, les classes | **Toujours pertinent** — niveau pivot |
| **Component** | `C4_Component` | Les composants d'**un** conteneur (handlers, slices, repos) | Les autres conteneurs en détail | **À la demande seulement**, sur un conteneur précis |

Le **Container est le niveau pivot** : commence toujours par lui, il est presque toujours le bon
niveau de discussion. Le **Component** est coûteux à maintenir et se périme vite — ne le produis
que si on te le demande explicitement, et pour **un seul** conteneur à la fois.

## Boundaries — grouper sans tout fusionner

- `System_Boundary(...)` : regroupe les conteneurs d'**un** système (cadre pointillé).
- `Enterprise_Boundary(...)` : regroupe plusieurs systèmes d'une même organisation.

Les frontières doivent être **explicites** : ce qui est dans la boundary t'appartient, ce qui est
dehors (`System_Ext`) est subi. Un Keycloak ou un RabbitMQ partagé reste **hors** de la boundary du
service.

## Convention de labels (empruntée à C4)

Un libellé de relation exprime l'**intention + le protocole**, jamais « utilise ».

| À éviter | À écrire |
|----------|----------|
| `Rel(spa, api, "utilise")` | `Rel(spa, api, "Lit/écrit les campagnes via", "HTTP/JSON")` |
| `Rel(api, db, "DB")` | `Rel(api, db, "Lit/écrit les campagnes via", "EF Core / TDS")` |
| `Rel(api, rabbit, "messages")` | `Rel(api, rabbit, "Publie les événements via", "AMQP")` |

Format : *verbe d'intention + objet métier* en libellé, *technologie/protocole* en technologie.

## Style & cohérence visuelle

Aligne-toi sur le skill **`shared-diagram-style`** (palette, légende, contraste) pour rester
cohérent avec les autres diagrammes du repo. Quand c'est possible, mappe les couleurs C4 sur cette
palette via des tags :

```plantuml
AddElementTag("metier", $bgColor="#1168bd")
AddElementTag("externe", $bgColor="#999999")
UpdateElementStyle("external_system", $bgColor="#999999")
```

La **légende est obligatoire** (`C4-PlantUML` la génère via `SHOW_LEGEND()` ou `LAYOUT_WITH_LEGEND()`).
Garde un contraste suffisant entre éléments métier (internes) et systèmes externes.

## Rendu — SANS Java local

**On ne suppose JAMAIS Java installé** sur le poste (standard = python/docker/node/dotnet). Le rendu
passe par **Docker** ou **Kroki**, jamais par un `plantuml.jar` local. **Backend unique recommandé :
le MCP Kroki** (voir `mcp/`, Kroki local) — les options Docker `plantuml`/Kroki HTTP ci-dessous ne
sont que des replis hors-MCP.

### Option A — Docker, image `plantuml/plantuml`

```bash
docker run --rm -v "$PWD":/work plantuml/plantuml -tpng /work/diagram.puml
# SVG (vectoriel) :
docker run --rm -v "$PWD":/work plantuml/plantuml -tsvg /work/diagram.puml
```

### Option B — Kroki (conteneur ou HTTP)

```bash
# Conteneur Kroki local
docker run --rm -p 8000:8000 yuzutech/kroki
# Puis POST du .puml et récupération du PNG
curl -s -X POST http://localhost:8000/plantuml/png \
  --data-binary @diagram.puml -o diagram.png
```

### Option C — MCP Kroki

Si un **MCP Kroki** est configuré, passe le source C4-PlantUML à l'outil de rendu et récupère
l'image — même résultat, sans gérer le conteneur à la main.

### Étapes obligatoires de rendu

1. **Valider la syntaxe avant de rendre** (un include manquant ou un `Rel` mal formé casse tout).
2. **Rendre** via Docker/Kroki/MCP (PNG ou SVG).
3. **Ouvrir l'image et la relire** : libellés lisibles, frontières correctes, pas de flèches qui se
   croisent en plat de spaghetti, protocoles présents. Si illisible, corrige et re-rends.

## Red flags

- Les trois niveaux (Context + Container + Component) entassés dans **un seul diagramme**.
- Des relations « utilise » / « appelle » **sans intention ni protocole**.
- Plus de **~20 éléments** sur un diagramme Container → re-découper ou remonter d'un niveau.
- **Pas de légende**, ou frontières (boundaries) implicites/absentes.
- **Technologies non indiquées** sur les conteneurs ou les relations.
- Un niveau Component produit « pour faire joli » alors que personne ne l'a demandé.

## Vérification

1. L'image a été **rendue et relue** (Docker/Kroki/MCP), pas seulement écrite en texte.
2. **Un diagramme par niveau** pertinent — jamais le tout-en-un. Container au minimum ; Context et
   Component uniquement s'ils apportent quelque chose.
3. Chaque relation porte un **label d'intention + protocole** ; chaque conteneur porte sa techno.
4. Légende présente, frontières explicites, ≤ ~20 éléments par diagramme.
5. Ce qui **n'est pas couvert** est listé explicitement (un conteneur non détaillé, un niveau non
   produit) — pas de troncature silencieuse, doctrine « en cas de doute, demande ».
