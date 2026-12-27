#!/usr/bin/env bash
# Lance le dashboard en local sur http://127.0.0.1:8050
set -euo pipefail
cd "$(dirname "$0")/.."
PYTHONPATH=src python -m app.dashboard
