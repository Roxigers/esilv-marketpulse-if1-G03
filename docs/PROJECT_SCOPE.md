# Cahier des charges - MarketPulse (G03 Gambling)

## 1. Équipe
| Membre | GitHub | Rôle principal |
|---|---|---|
| James HIM | Roxigers | cadrage, fondations, alignement |
| Ruben Salaun | rsln0 | acquisition, dashboard, remise |
| Leyan VERY | LeyanVery | calculs, interactions |

Référent : Steve Patrick Lionel ELANGA NKO O
Dépôt : esilv-marketpulse-if1-G03

## 2. Question financière
Sur un an, comment deux valeurs technologiques du CAC 40 exposées différemment à l’intelligence
artificielle, STMicroelectronics (composants) et Capgemini (services informatiques), se sont-elles
comportées face à l’indice ?
L’effet de l’IA est une hypothèse d’interprétation : les cours seuls ne prouvent pas une cause.
Public visé : un investisseur débutant intéressé par la technologie française.

## 3. Univers
| Rôle | Nom | Ticker Yahoo | Place | Lien avec l’indice |
|---|---|---|---|---|
| Indice | CAC 40 | ^FCHI | Euronext Paris | référence |
| Instrument A | STMicroelectronics | STMPA.PA | Euronext Paris | membre de l’indice |
| Instrument B | Capgemini | CAP.PA | Euronext Paris | membre de l’indice |

Source : Yahoo Finance via `yfinance`. Devise : EUR.

## 4. Données et hypothèses
- Période : 1 an glissant. Fréquence : quotidienne.
- Prix : clôture ajustée (dividendes et splits) pour les actions, clôture pour l’indice.
- Alignement : seules les dates communes aux trois séries sont gardées.
- Valeurs manquantes : la date est retirée, sans interpolation ; le nombre est signalé.
- Limite : ^FCHI est un indice de prix (sans dividendes réinvestis), ce qui avantage
  légèrement une action ajustée des dividendes dans la comparaison.

## 5. KPI et dashboard
- Performance sur la période (%), pour les trois séries.
- Écart de performance de STMicroelectronics et de Capgemini face à l’indice (points).
- Rendement moyen par jour (%), pour les trois séries.
- Graphique des trois courbes en base 100.
- Contrôle interactif : choix de la période (1 mois, 3 mois, 6 mois, 1 an).
- Message explicite si les données sont absentes ou incomplètes.

Croquis : titre, sélecteur de période, tableau des KPI, graphique, date et source des données.

## 6. Backlog
Voir [BACKLOG.md](BACKLOG.md) et les Issues GitHub du dépôt.

## 7. Lancement, risques, exclusions
- Tests : `./scripts/check.sh`. Lancement du dashboard : décrit dans le README.
- Risques : Yahoo indisponible ou format modifié ; les tests utilisent des données locales
  fictives et ne sollicitent aucun fournisseur.
- Exclus : Bloomberg, déploiement, conteneurs, conseil en investissement.
