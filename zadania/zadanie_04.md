# Zadanie 04: Testy jednostkowe i linter w lokalnym skrypcie

## Cel
Zautomatyzowanie weryfikacji jakości kodu Pythona jednym poleceniem przed wysłaniem zmian na serwer.

## Wymagania
W katalogu `projekty_startowe/py_walidator/` znajdują się pliki `validator.py`, `test_validator.py` oraz `requirements.txt`.
1. Rozszerz funkcję `is_valid_password` w `validator.py` o jeden dodatkowy warunek (np. wymaganie co najmniej jednego znaku specjalnego z zestawu `!@#$%^&*`) i dopisz odpowiedni test jednostkowy w `test_validator.py`.
2. Utwórz w katalogu `projekty_startowe/py_walidator/` skrypt `check.sh` (z `set -euo pipefail`), który:
   - tworzy lub aktywuje środowisko wirtualne `.venv` (jeśli nie istnieje),
   - instaluje zależności z `requirements.txt`,
   - uruchamia linter `ruff check .`,
   - uruchamia testy `pytest -v`.

## Kryteria akceptacji
- Uruchomienie `./projekty_startowe/py_walidator/check.sh` kończy się sukcesem (wszystkie testy zielone, zero ostrzeżeń lintera).
- Celowe zepsucie formatowania lub warunku w `validator.py` powoduje przerwanie skryptu z kodem błędu różnym od zera.

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Pamiętaj o zaktualizowaniu istniejącego testu `test_valid_password()`, jeśli dodasz wymóg znaku specjalnego (np. `"Merito2026!"`).
- W skrypcie `check.sh` warto użyć `cd "$(dirname "$0")"`, aby skrypt działał niezależnie od katalogu, z którego go wywołasz.
- Jeśli nie masz lokalnie uprawnień do `venv` na systemowym Pythonie (Debian/Ubuntu), sprawdź pakiet `python3-venv`.

</details>
