# Modèle — Rétrospective du pilote

> **À qui s'adresse ce document** : au référent de l'équipe pilote et au propriétaire de la doctrine, qui rédigent la rétrospective ; au sponsor, qui prend la décision go / no-go.
> **Ce que vous saurez après l'avoir lu** : comment structurer la rétrospective d'un pilote d'IA en développement, quelles données y mettre, et comment présenter une recommandation au sponsor.
> **Temps de lecture** : 10 minutes (gabarit) ; rédaction : 1 à 2 jours, à partir des données collectées pendant le pilote.

## Sommaire

1. [Mode d'emploi](#mode-demploi)
2. [Gabarit](#gabarit)
3. [Exemple rempli](#exemple-rempli)
4. [Adapter à votre contexte](#adapter-à-votre-contexte)
5. [Pour aller plus loin](#pour-aller-plus-loin)

---

## Mode d'emploi

- La rétrospective clôt la phase 3 de la [feuille de route d'adoption](../20-feuille-de-route-d-adoption.md#34-phase-3--pilote-une-équipe-un-dépôt-6-à-8-semaines). Elle **alimente la décision go / no-go** ; elle ne la prend pas.
- Les **critères go / no-go** doivent avoir été écrits **avant** le pilote : on les recopie ici, on ne les invente pas après coup.
- Les chiffres viennent de la collecte décrite dans [22 — Mesure et amélioration continue](../22-mesure-et-amelioration-continue.md). Chaque chiffre est comparé à la **baseline**.
- **Aucun nom de personne, aucun indicateur individuel** : tendances d'équipe uniquement.
- Les **échecs et surprises** sont aussi importants que les succès. Une rétrospective sans point négatif n'est pas crédible.
- Si un agent prépare un premier jet (par exemple avec le skill `team-metrics`), c'est un **brouillon** (P13) relu et complété par le référent.
- Recueillez les retours qualitatifs par un **atelier d'équipe** de 90 minutes et un **sondage anonyme**.

---

## Gabarit

Copiez le bloc ci-dessous dans `docs/ia-pilote/retrospective-pilote.md` (ou l'emplacement prévu par votre fichier d'instructions du dépôt).

```markdown
# Rétrospective du pilote IA — <équipe> — <dépôt>

| Champ | Valeur |
|---|---|
| Période | du <date> au <date> (<n> semaines) |
| Équipe | <nom de l'équipe>, <n> personnes (<rôles>) |
| Dépôt | <dépôt> |
| Doctrine | version de départ <x.y.z> → version de fin <x.y.z> |
| Outillage | <harnais / modèles / connecteurs, par catégorie, cf. ADR-nnn> |
| Rédaction | <rôles des rédacteurs> — statut : brouillon / validé |

## 1. Résumé en cinq lignes
<Ce qui a été tenté, ce qui a marché, ce qui n'a pas marché, la recommandation.>

## 2. Objectifs et résultats
| Objectif fixé au cadrage | Résultat | Atteint ? |
|---|---|---|
| | | ✅ / ⚠️ / ❌ |

## 3. Périmètre réel
- Tickets traités : <n> (bugs <n>, stories <n>, refactoring / tests / docs <n>)
- Tickets jugés non adaptés à l'IA : <n> — raisons : <…>
- Part de tickets « simples » : <%> (à comparer à la répartition habituelle : <%>)
- Agents utilisés : <liste> ; agents non utilisés et pourquoi : <…>

## 4. Métriques comparées à la baseline
| Indicateur | Baseline | Pilote | Tendance | Commentaire |
|---|---|---|---|---|
| Findings confirmés (%) | — | | | |
| Faux positifs (%) et cause principale | — | | | |
| Couverture du plancher (%) | — | | | |
| Passes de revue par PR (médiane) | | | | |
| Délai de cycle (médiane, jours) | | | | |
| Défauts échappés (pour 100 tickets) | | | | |
| Commits correctifs tracés `Corrige:` (%) | | | | |
| Tranches avec test vu rouge (%) | — | | | |
| Stabilité de la CI (% verte) | | | | |
| Consommation (unités / PR) | — | | | |
| Satisfaction (/5) | | | | |

## 5. Ce qui a bien marché
1. <…>

## 6. Ce qui n'a pas marché
1. <…>

## 7. Faux positifs : causes et actions
| Cause | Occurrences | Action menée | Effet |
|---|---|---|---|

## 8. Incidents et quasi-incidents
| Date | Nature | Gravité | Traitement | Leçon |
|---|---|---|---|---|

## 9. Retours de l'équipe (verbatims anonymes)
- « <…> »

## 10. Coût
| Poste | Prévu | Réel | Écart |
|---|---|---|---|

## 11. Évolutions de doctrine
| Décision | Changement | Version |
|---|---|---|
| DD-nnn | | |

Demandes restant ouvertes : <…>

## 12. Critères go / no-go (fixés au cadrage)
| Critère | Seuil | Résultat | Verdict |
|---|---|---|---|

## 13. Options et recommandation
| Option | Pour | Contre |
|---|---|---|
| Étendre | | |
| Prolonger | | |
| Réorienter | | |
| Suspendre | | |

**Recommandation** : <option>, parce que <…>.
**Conditions** : <…>

## 14. Plan d'action
| Action | Responsable (rôle) | Échéance |
|---|---|---|

## 15. Limites de cette rétrospective
- <Ce que les données ne permettent pas d'affirmer.>

## 16. Décision du sponsor
<Renseigné par le sponsor : décision, date, conditions.>
```

---

## Exemple rempli

```markdown
# Rétrospective du pilote IA — équipe catalogue — dépôt Atlas

| Champ | Valeur |
|---|---|
| Période | du 2027-02-22 au 2027-04-16 (8 semaines) |
| Équipe | catalogue, 7 personnes (5 développeurs dont 2 juniors, 1 architecte, 1 PO) |
| Dépôt | atlas (modules catalogue et, ponctuellement, clients) |
| Doctrine | version de départ 0.1.0 → version de fin 1.0.0 |
| Outillage | harnais local, deux modèles (un fort, un rapide), connecteurs MCP forge et ticketing en lecture seule pour le triage — cf. ADR-012 |
| Rédaction | référent de l'équipe, propriétaire de la doctrine — statut : validé |

## 1. Résumé en cinq lignes
L'équipe a traité 46 tickets avec le dispositif, du triage à la revue formelle.
Le taux de faux positifs est passé de 41 % (semaines 1-2) à 19 % (semaines 7-8), surtout grâce au fichier d'instructions du dépôt.
Les défauts échappés baissent légèrement ; le délai de cycle est stable.
Le front est moins bien servi que le back (tests front peu couverts, plancher front trop générique).
Recommandation : étendre à deux équipes, à condition d'instancier d'abord le skill `front-testing`.

## 2. Objectifs et résultats
| Objectif fixé au cadrage | Résultat | Atteint ? |
|---|---|---|
| Atteindre le niveau 3 sur l'équipe pilote | Tranches TDD et revues formelles en routine depuis la semaine 5 | ✅ |
| Faux positifs < 30 % en fin de pilote | 19 % sur les semaines 7-8 | ✅ |
| Pas de hausse des défauts échappés | 3,1 → 2,6 pour 100 tickets | ✅ |
| Délai de cycle stable ou en baisse | 4,2 → 4,0 jours (médiane) | ✅ |
| Doctrine 1.0.0 publiée | Publiée en semaine 8 | ✅ |
| Self-review sur 80 % des PR | 71 % | ⚠️ |

## 3. Périmètre réel
- Tickets traités : 46 (bugs 19, stories 18, refactoring / tests / docs 9)
- Tickets jugés non adaptés à l'IA : 4 — refonte des droits d'accès (décision d'architecture non tranchée), 2 bugs intermittents non reproductibles, 1 migration du stockage des images.
- Part de tickets « simples » : 35 % (répartition habituelle de l'équipe : environ 40 %)
- Agents utilisés : ticket-triage, story-writer, feature-implement, bug-fix, implementer, self-review, review-coordinator et ses workers, review-fix.
- Agents non utilisés : campagnes (bug-hunter, repo-audit), hors périmètre du pilote ; ci-change et ops-change, aucun besoin.

## 4. Métriques comparées à la baseline
| Indicateur | Baseline | Pilote | Tendance | Commentaire |
|---|---|---|---|---|
| Findings confirmés (%) | — | 59 → 81 | ↗ | Semaines 1-2 puis 7-8 |
| Faux positifs (%) et cause principale | — | 41 → 19 | ↘ | « doctrine non trouvée » au début |
| Couverture du plancher (%) | — | 92 → 100 | ↗ | Matrices incomplètes en semaine 1 (gabarit mal chargé) |
| Passes de revue par PR (médiane) | 2,4 | 1,8 | ↘ | |
| Délai de cycle (médiane, jours) | 4,2 | 4,0 | → | Ralenti en semaines 1-3, puis plus rapide |
| Défauts échappés (pour 100 tickets) | 3,1 | 2,6 | ↘ | Faible volume : prudence |
| Commits correctifs tracés `Corrige:` (%) | — | 88 | — | Lint ajouté en semaine 3 |
| Tranches avec test vu rouge (%) | — | 97 | — | 2 tranches sans rouge, refaites |
| Stabilité de la CI (% verte) | 94 | 95 | → | |
| Consommation (unités / PR) | — | 1,6 | — | Base du budget d'extension |
| Satisfaction (/5) | 3,1 (sondage initial) | 3,9 | ↗ | 6 personnes sur 7 souhaitent continuer |

## 5. Ce qui a bien marché
1. Le triage : les tickets arrivent en atelier avec une cause candidate et des questions précises pour la PO.
2. Le TDD par tranches : les juniors disent mieux comprendre le code qu'ils livrent.
3. La matrice de couverture : l'architecte sait ce qui n'a pas été vérifié et cible sa relecture.
4. La traçabilité `Corrige:` / `Refs: PROJ-…` : chaque fil de revue a son commit.

## 6. Ce qui n'a pas marché
1. Semaines 1-2 : beaucoup de faux positifs, les agents ne trouvaient pas les ADR (rangées dans un dossier non déclaré).
2. Le plancher front est trop générique : findings d'accessibilité justes mais peu de findings de correctness front.
3. La self-review est sautée sur les petites PR « urgentes » (71 % au lieu de 80 %).
4. Deux connecteurs ont été indisponibles une demi-journée : le mode dégradé a fonctionné, mais l'équipe ne savait pas quoi faire des étapes manuelles listées.

## 7. Faux positifs : causes et actions
| Cause | Occurrences | Action menée | Effet |
|---|---|---|---|
| doctrine-non-trouvee | 14 | Emplacement des ADR et specs déclaré dans le fichier d'instructions du dépôt | Quasi disparu dès la semaine 3 |
| hors-perimetre | 6 | Clarification du cadrage du périmètre dans review-protocol (DD-004) | En baisse |
| regle-inadaptee | 4 | Item FRONT-PL-09 rendu conditionnel (DD-005) | Disparu |
| lecture-erronee | 5 | Cas d'évaluation ajoutés | À suivre |

## 8. Incidents et quasi-incidents
| Date | Nature | Gravité | Traitement | Leçon |
|---|---|---|---|---|
| 2027-03-09 | Ticket PROJ-140 contenant une consigne adressée aux agents | Quasi-incident | Signalé comme anomalie par ticket-triage, aucune action | P4/P5 efficaces ; cas ajouté aux évaluations |
| 2027-03-24 | Auto-acceptation des commandes activée sur un poste pour « aller plus vite » | Mineure | Retour au mode « demander » ; rappel G4 | Politique centrale à imposer dans la configuration distribuée |

## 9. Retours de l'équipe (verbatims anonymes)
- « Je passe plus de temps à lire, mais je relis mieux. »
- « Les questions de l'agent m'ont obligée à préciser la story : c'était utile, mais frustrant au début. »
- « Les rapports de la première semaine, je ne les lisais plus. »
- « J'aimerais un plancher front aussi précis que le plancher back. »

## 10. Coût
| Poste | Prévu | Réel | Écart |
|---|---|---|---|
| Formation | 10 j | 10,5 j | +5 % |
| Apprentissage (capacité réservée) | 42 j | 47 j | +12 % |
| Doctrine (propriétaire + mainteneurs) | 15 j | 21 j | +40 % — corrections plus nombreuses que prévu en début de pilote |
| Consommation | 90 unités | 74 unités | −18 % |

## 11. Évolutions de doctrine
| Décision | Changement | Version |
|---|---|---|
| DD-003 | Le fichier d'instructions du dépôt est obligatoire avant toute revue | 0.3.0 |
| DD-004 | Cadrage explicite du périmètre (code modifié vs préexistant) | 0.4.0 |
| DD-005 | Item FRONT-PL-09 conditionnel | 0.4.1 |
| DD-006 | Gabarit de rapport de revue v2 (résumé + lots) | 1.0.0 |

Demandes restant ouvertes : plancher de correctness front plus précis ; guide « que faire en mode dégradé ».

## 12. Critères go / no-go (fixés au cadrage)
| Critère | Seuil | Résultat | Verdict |
|---|---|---|---|
| Incidents de sécurité | 0 | 0 (1 quasi-incident maîtrisé) | ✅ |
| Faux positifs | < 30 % et en baisse | 19 %, en baisse | ✅ |
| Défauts échappés | pas de hausse | 3,1 → 2,6 | ✅ |
| Délai de cycle | stable ou en baisse | 4,2 → 4,0 | ✅ |
| CI | pas de dégradation | 94 → 95 % | ✅ |
| Satisfaction | ≥ 3,5 et majorité pour continuer | 3,9 ; 6 / 7 | ✅ |
| Doctrine 1.0.0 épinglée | oui | oui | ✅ |

## 13. Options et recommandation
| Option | Pour | Contre |
|---|---|---|
| Étendre à 2 équipes | Critères atteints ; référent prêt à former | Plancher front encore faible |
| Prolonger de 4 semaines | Plus de données, plancher front amélioré | Perte de dynamique ; coût |
| Réorienter (autre dépôt) | — | Aucun motif |
| Suspendre | — | Aucun motif |

**Recommandation** : étendre à deux équipes (clients et facturation).
**Conditions** : instancier `front-testing` et compléter `front-correctness-checklist` avant la vague 1 ; imposer par politique les confirmations de commandes ; rendre la case self-review obligatoire dans le gabarit de PR.

## 14. Plan d'action
| Action | Responsable (rôle) | Échéance |
|---|---|---|
| Instancier front-testing, compléter le plancher front | Mainteneurs | 2027-05-07 |
| Politique centrale : confirmations non désactivables | Propriétaire de la doctrine | 2027-04-30 |
| Fiche « mode dégradé : que faire » | Référent catalogue | 2027-04-30 |
| Former les référents clients et facturation | Référent catalogue | 2027-05-14 |
| Case self-review obligatoire dans le gabarit de PR | Architecte | 2027-04-23 |

## 15. Limites de cette rétrospective
- 46 tickets : les variations de défauts échappés ne sont pas statistiquement significatives.
- Effet de nouveauté possible : l'équipe était volontaire et observée.
- Le temps de relecture humaine n'a été mesuré que par estimation déclarative.

## 16. Décision du sponsor
Go pour l'extension aux équipes clients et facturation à partir du 2027-05-17, sous les conditions listées. Revue à la fin de la vague 1. — 2027-04-21
```

---

## Adapter à votre contexte

- **Pilote court ou petite équipe** : fusionnez les sections 5, 6 et 9 ; gardez obligatoirement les sections 4, 12, 13 et 15.
- **Secteur régulé** : ajoutez une section « Conformité » (analyse d'impact, journalisation, localisation des données vérifiées) et faites signer la rétrospective par la sécurité.
- **Plusieurs pilotes en parallèle** : une rétrospective par pilote, puis une synthèse comparant les contextes, jamais les personnes.
- **Sous-traitance** : partagez la rétrospective avec le client si le contrat le prévoit, après en avoir retiré toute information concernant d'autres clients.

---

## Pour aller plus loin

- [20 — Feuille de route d'adoption](../20-feuille-de-route-d-adoption.md) : phases, critères go / no-go.
- [22 — Mesure et amélioration continue](../22-mesure-et-amelioration-continue.md) : indicateurs, qualification des findings, ROI.
- [21 — Gouvernance de la doctrine](../21-gouvernance-de-la-doctrine.md) : évolutions de doctrine issues du pilote.
- [Modèle de registre de doctrine](modele-registre-doctrine.md).
- [Index des modèles](README.md).
