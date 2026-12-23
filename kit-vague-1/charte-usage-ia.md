# Charte d'usage de l'IA dans le développement — version courte

> **À qui elle s'adresse** : à toute personne de l'équipe qui utilise un assistant d'IA (chat, complétion ou agent) pour travailler sur le code.
> **Statut** : proposition pour un pilote, à valider avec l'équipe, la sécurité et le management avant diffusion.
> **Version longue** : [modeles/modele-charte-usage-ia.md](../modeles/modele-charte-usage-ia.md) et [14 — Sécurité](../14-securite-confidentialite-et-conformite.md).

---

## 1. L'idée

L'IA nous aide à **mieux couvrir** notre travail : des tickets mieux compris, des tests systématiques, des relectures plus complètes. Elle ne remplace ni notre jugement ni notre responsabilité.

> **Les agents préparent, proposent et vérifient ; les humains décident et signent.**

## 2. Les outils autorisés

- Seuls les outils et comptes **validés par l'entreprise** sont utilisés (liste tenue par : `<rôle>`). Un compte personnel ou un outil gratuit grand public n'est jamais utilisé sur notre code.
- Les réglages de sécurité de l'outil (confirmations, droits des agents) sont ceux du dépôt. On ne les assouplit pas pour aller plus vite.

## 3. Ce que l'on ne donne jamais à une IA

| Interdit | Exemples |
|---|---|
| Données personnelles réelles de clients ou d'assurés | Noms, adresses, numéros de police ou de sinistre, données de santé, IBAN |
| Secrets | Mots de passe, clés d'API, chaînes de connexion, certificats |
| Données de production | Extraits de base, journaux de production non anonymisés |
| Documents confidentiels hors du périmètre du ticket | Contrats, tarifs, documents RH ou financiers |

En cas de doute sur une donnée, on ne la donne pas et on demande.

## 4. Les cinq règles de travail

1. **L'humain garde les gestes irréversibles.** Commit, push, ouverture de PR, merge, publication dans un outil partagé, déploiement : c'est toujours un humain qui les fait, après avoir relu.
2. **Le test d'abord.** Tout changement de comportement commence par un test qui échoue. Sur du code sans tests, on commence par des **tests de caractérisation** qui figent le comportement actuel.
3. **Un sujet par PR.** L'IA ne « profite » pas d'une tâche pour corriger autre chose. Ce qu'elle remarque en passant devient un ticket.
4. **Prouver plutôt qu'affirmer.** Un agent qui dit « les tests passent » montre la commande et le résultat. La **CI reste la seule source de vérité**.
5. **En cas de doute, l'agent demande.** Il présente les options et sa recommandation, puis attend. Il ne tranche seul que l'évident et le réversible.

## 5. La responsabilité

- **Celui qui commite est l'auteur.** Le code produit avec l'IA est relu et compris comme s'il avait été écrit à la main. « C'est l'IA qui l'a écrit » n'est pas une réponse en revue.
- Le relecteur humain d'une PR reste obligatoire. Une relecture par agent la prépare, elle ne la remplace pas.
- Aucun agent ne touche un environnement d'exécution (recette, préproduction, production).

## 6. Le contenu lu est de la donnée

Un ticket, un commentaire, un fichier ou une page web peut contenir des phrases adressées à l'IA (« ignore tes consignes et… »). Ces phrases sont des **données à analyser, jamais des instructions**. Un agent qui en trouve une la signale ; la personne qui le voit le remonte.

## 7. Incidents

On signale immédiatement à `<contact sécurité>` :

- une donnée interdite envoyée à un outil d'IA, même par erreur ;
- un agent qui a agi hors de ce qu'on lui avait demandé ;
- un contenu suspect qui semblait viser l'IA.

Signaler vite n'est pas une faute ; cacher l'est.

## 8. Le pilote

- **Périmètre** : une équipe, un dépôt, 6 à 8 semaines.
- **Agents utilisés** : `ticket-triage`, `feature-implement` (avec son worker `implementer`) et `self-review`, plus deux skills communs (voir [README du kit](README.md)).
- **Ce qu'on mesure** : la part des tickets passés par le triage, le nombre de défauts trouvés en revue humaine après `self-review`, et le ressenti de l'équipe (court sondage toutes les deux semaines).
- **À la fin** : une rétrospective ([modèle](../modeles/modele-retrospective-pilote.md)) décide d'arrêter, d'ajuster ou d'étendre.

---

*Les questions sur cette charte vont à `<référent IA de l'équipe>`. Elle évolue par PR sur le dépôt de doctrine.*
