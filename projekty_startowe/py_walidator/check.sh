#!/usr/bin/env bash
set -euo pipefail

# Przejdź do folderu, w którym leży skrypt (działa z dowolnego miejsca)
cd "$(dirname "$0")"

# Na Windowsie jest "python", na Linuksie często tylko "python3"
if command -v python >/dev/null 2>&1; then PY=python; else PY=python3; fi

if [[ ! -d .venv ]]; then
  "$PY" -m venv .venv
fi

# Windows: .venv/Scripts, Linux/macOS: .venv/bin
if [[ -f .venv/Scripts/activate ]]; then
  source .venv/Scripts/activate
else
  source .venv/bin/activate
fi

pip install -q -r requirements.txt
pip install -q -e .

echo "==> Kontrola jakości (ruff)..."
ruff check .

echo "==> Testy jednostkowe (pytest)..."
pytest -v