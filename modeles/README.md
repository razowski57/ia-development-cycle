# Modèles prêts à copier

> **À qui s'adresse ce dossier** : à toute personne qui rédige, vérifie ou met en place un livrable du process de développement assisté par IA (développeur, architecte, PO/BA, mainteneur de la doctrine, responsable de la démarche).
> **Comment l'utiliser** : chaque fichier explique **quand** utiliser le modèle, donne le **gabarit** à copier (bloc de code) et un **exemple rempli** sur le produit fictif *Atlas* de l'entreprise fictive *Exemplia*.

## Modèles du cycle de développement

| Étape | Modèle | Produit par | Lu par |
|---|---|---|---|
| Cadrage | [modele-user-story.md](modele-user-story.md) | `story-writer`, PO/BA | PO, équipe |
| Cadrage | [modele-note-brainstorm.md](modele-note-brainstorm.md) | `brainstorm` | Architecte, équipe |
| Cadrage | [modele-adr.md](modele-adr.md) | `spec-writer`, architecte | Équipe, futurs relecteurs |
| Cadrage | [modele-spec-technique.md](modele-spec-technique.md) | `spec-writer` | Équipe |
| Triage | [modele-rapport-de-triage.md](modele-rapport-de-triage.md) | `ticket-triage` | Développeur |
| Plan | [modele-plan-de-tranches.md](modele-plan-de-tranches.md) | `feature-implement`, `bug-fix` | Développeur (validation) |
| Avant PR | [modele-fichier-de-correction.md](modele-fichier-de-correction.md) | `self-review` | Le modèle qui corrige |
| PR | [modele-description-pr.md](modele-description-pr.md) | Développeur, aidé de l'agent | Relecteurs |
| Revue | [modele-rapport-de-review.md](modele-rapport-de-review.md) | `review-coordinator` | Architecte, auteur |
| Revue | [modele-finding.md](modele-finding.md) | Workers `review-*` | Coordinateur, auteur |
| Revue | [modele-matrice-de-couverture.md](modele-matrice-de-couverture.md) | Workers `review-*` | Coordinateur, architecte |
| Revue | [modele-post-de-lot.md](modele-post-de-lot.md) | `review-coordinator` (après validation) | Correcteur |
| Correction | [modele-reponse-fil-de-revue.md](modele-reponse-fil-de-revue.md) | Développeur, `review-fix` | Relecteur |
| Dette | [modele-ticket-issu-de-revue.md](modele-ticket-issu-de-revue.md) | `review-coordinator`, `repo-audit`, `bug-hunter` (après validation) | Backlog, PO |
| Livraison | [modele-note-de-migration.md](modele-note-de-migration.md) | `spec-writer`, développeur | Équipe, exploitation |

## Modèles pour mettre en place et gouverner le dispositif

| Usage | Modèle | Pour qui |
|---|---|---|
| Écrire un agent | [modele-agent.md](modele-agent.md) | Mainteneurs de la doctrine |
| Écrire un skill | [modele-skill.md](modele-skill.md) | Mainteneurs, référents de stack |
| Instructions permanentes d'un dépôt | [modele-fichier-instructions-depot.md](modele-fichier-instructions-depot.md) | Chaque équipe |
| Politique d'usage de l'IA | [modele-charte-usage-ia.md](modele-charte-usage-ia.md) | Direction, sécurité, juridique |
| Bilan du pilote | [modele-retrospective-pilote.md](modele-retrospective-pilote.md) | Responsable de la démarche |
| Registre des décisions de doctrine | [modele-registre-doctrine.md](modele-registre-doctrine.md) | Propriétaire de la doctrine |

## Règles communes à tous les modèles

1. **Ne rien inventer** : un champ inconnu reste `à compléter` ou devient une question.
2. **Dater et situer** : date, ticket, SHA quand le document porte sur du code.
3. **Prouver** : commandes lancées et résultats bruts plutôt qu'affirmations (P11).
4. **Sévérité canonique** pour tout ce qui relève de la revue : 🔴 bloquant · 🟠 majeur · 🟡 mineur · ⚪ suggestion — toujours le mot avec la pastille.
5. **Aucun secret ni donnée réelle** dans un modèle rempli.
6. **Brouillon** tant qu'un humain n'a pas validé (P13).
7. **Adapter** : les modèles sont un point de départ ; retirez ce qui ne sert pas, consignez vos écarts dans le registre de doctrine.

## Pour aller plus loin

- [../README.md](../README.md)
- [../06-cycle-de-vie-d-un-ticket-avec-l-ia.md](../06-cycle-de-vie-d-un-ticket-avec-l-ia.md)
- [../09-revue-de-code-assistee.md](../09-revue-de-code-assistee.md)
- [../21-gouvernance-de-la-doctrine.md](../21-gouvernance-de-la-doctrine.md)
