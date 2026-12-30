# MarketPulse - G03 Gambling

Comparaison de STMicroelectronics (STMPA.PA) et Capgemini (CAP.PA) au CAC 40 (^FCHI).

Cahier des charges : [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md)

## Installation (Linux / Codespaces, Python 3.12)

```bash
git clone https://github.com/Roxigers/esilv-marketpulse-if1-G03.git
cd esilv-marketpulse-if1-G03
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Sous Windows (PowerShell), après le clone :

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

## Vérifications

```bash
./scripts/check.sh
```

## Données

Source : Yahoo Finance via `yfinance`, clôtures quotidiennes sur 1 an glissant.
Les actions sont ajustées des dividendes et splits ; le CAC 40 est un indice de prix.
Une erreur explicite est levée si Yahoo est indisponible ou ne renvoie rien.

Vérifier l’acquisition (connexion requise) :

```bash
PYTHONPATH=src python -c "from data.yahoo import fetch_all; print(fetch_all())"
```

Les fichiers de `tests/fixtures/` contiennent des cours fictifs, réservés aux tests hors ligne.

## Dashboard

```bash
./scripts/run.sh
```

Sous Windows (PowerShell) :

```powershell
$env:PYTHONPATH = "src"
.venv\Scripts\python -m app.dashboard
```

Puis ouvrir <http://127.0.0.1:8050>. La page affiche la performance des trois séries,
l’écart de chaque action face au CAC 40 (en points), le rendement moyen par jour
et les courbes en base 100.

Le sélecteur propose 1 mois, 3 mois, 6 mois ou 1 an (par défaut). Le tableau, le graphique
et les dates sont recalculés, avec une base 100 au premier jour de la période choisie.
Si ce jour tombe un week-end ou un jour férié, le calcul part de la séance suivante.

## Conclusion

Du 30/12/2025 au 29/12/2026 :

| Série | Performance | Écart face au CAC 40 |
|---|---|---|
| CAC 40 | +2,8 % | - |
| STMicroelectronics | +89,2 % | +86,4 points |
| Capgemini | -5,7 % | -8,5 points |

Sur un an, STMicroelectronics a largement battu l’indice et Capgemini a fait un peu moins bien.
Les deux actions ont eu des parcours opposés : STMicroelectronics a triplé jusqu’en juin avant de
reperdre une partie de sa hausse, alors que Capgemini a chuté jusqu’en juillet puis presque tout
rattrapé. Le résultat dépend donc beaucoup de la période choisie : sur 6 mois, c’est Capgemini
qui passe devant.

## État du projet

Version finale : acquisition, alignement, calculs, dashboard et choix de la période.

Limites :

- les cours sont chargés une seule fois : relancer le dashboard pour les actualiser ;
- le CAC 40 ne compte pas les dividendes, ce qui avantage légèrement les actions.
