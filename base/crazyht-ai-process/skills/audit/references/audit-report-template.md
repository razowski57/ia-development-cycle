# Template — Rapport d'Audit

## Structure du rapport

```markdown
# Audit technique — {Nom du repo}

## Informations

| Champ | Valeur |
|-------|--------|
| **Repo** | {URL ou chemin} |
| **Date** | {YYYY-MM-DD} |
| **Stack** | {.NET 10, React 19, TypeScript 5.9, ...} |
| **Taille** | {nombre de projets, fichiers, lignes} |

## Score global

| Catégorie | Note | Commentaire |
|-----------|------|-------------|
| Architecture | {A/B/C/D} | {résumé en 1 ligne} |
| Qualité code | {A/B/C/D} | {résumé} |
| Tests | {A/B/C/D} | {résumé} |
| API | {A/B/C/D} | {résumé} |
| Sécurité | {A/B/C/D} | {résumé} |
| Dépendances | {A/B/C/D} | {résumé} |
| CI/CD | {A/B/C/D} | {résumé} |
| Documentation | {A/B/C/D} | {résumé} |

**Score moyen** : {moyenne des notes}

## Détail par catégorie

### Architecture — {Note}

#### Points forts
- {ce qui est bien fait}

#### Issues
| # | Sévérité | Description | Impact | Effort |
|---|----------|-------------|--------|--------|
| A-1 | 🟠 Majeur | {description} | Élevé | Moyen |

#### Recommandations
- {action corrective}

---

### Qualité code — {Note}

#### .NET
| # | Sévérité | Description | Fichiers impactés |
|---|----------|-------------|-------------------|
| QN-1 | 🟡 Mineur | {description} | {liste ou pattern} |

#### React
| # | Sévérité | Description | Fichiers impactés |
|---|----------|-------------|-------------------|
| QR-1 | 🟡 Mineur | {description} | {liste ou pattern} |

---

### Tests — {Note}

| Métrique | Valeur | Cible |
|----------|--------|-------|
| Couverture globale | {%} | 80% |
| Tests unitaires | {n} | — |
| Tests intégration | {n} | — |
| Tests E2E | {n} | — |

#### Issues
| # | Description |
|---|-------------|
| T-1 | {zones non testées, tests fragiles, etc.} |

---

{... sections similaires pour API, Sécurité, Dépendances, CI/CD, Documentation ...}

## Plan d'action

### Quick wins (impact élevé, effort faible)
| # | Action | Catégorie | Estimation |
|---|--------|-----------|------------|
| 1 | {action} | {catégorie} | {S/M/L} |

### Planifier (impact élevé, effort élevé)
| # | Action | Catégorie | Estimation |
|---|--------|-----------|------------|
| 1 | {action} | {catégorie} | {S/M/L} |

### Opportunités (impact faible, effort faible)
| # | Action | Catégorie | Estimation |
|---|--------|-----------|------------|
| 1 | {action} | {catégorie} | {S/M/L} |

## Conclusion

{Synthèse en 3-5 phrases. Forces principales, risques identifiés, prochaines étapes.}
```

## Règles de rédaction

- Chaque catégorie est évaluée indépendamment
- Le scoring est justifié par les issues trouvées (pas d'impression subjective)
- Le plan d'action est priorisé par la matrice impact/effort
- Les quick wins sont identifiés en premier (résultats rapides pour motiver)
- Les issues citent les fichiers ou patterns concernés (pas de généralités)
- La conclusion ne répète pas les détails — elle donne la vision d'ensemble
