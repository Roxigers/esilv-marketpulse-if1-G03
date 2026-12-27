# MarketPulse - G03 Gambling

Comparaison de STMicroelectronics (STMPA.PA) et Capgemini (CAP.PA) au CAC 40 (^FCHI).

Cahier des charges : [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md)

## Installation (Linux / Codespaces, Python 3.12)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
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

## État du projet

Acquisition et alignement des trois séries disponibles ; le dashboard n’est pas encore développé.
