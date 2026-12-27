#!/usr/bin/env bash
# Lance les mêmes contrôles que la CI.
set -euo pipefail
cd "$(dirname "$0")/.."
ruff check .
ruff format --check .
python -m pytest -q
