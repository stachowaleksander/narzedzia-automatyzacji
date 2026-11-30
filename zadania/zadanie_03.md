# Zadanie 03: Budowanie paczki Pythona (`pyproject.toml` + `python -m build`)

## Cel
Przygotowanie powtarzalnego sposobu pakowania aplikacji Pythona do standardowych formatów dystrybucyjnych (`.whl` oraz `.tar.gz`), tak aby można było ją instalować i uruchamiać jako polecenie CLI.

## Wymagania
W katalogu `projekty_startowe/py_walidator/` znajduje się gotowy kod w układzie `src/py_walidator/`.
1. Utwórz w `projekty_startowe/py_walidator/` plik `pyproject.toml`, który:
   - definiuje system budowania (`setuptools`),
   - opisuje metadane paczki (`name = "py-walidator"`, `version = "0.1.0"`, `requires-python = ">=3.11"`),
   - rejestruje punkt wejścia CLI w sekcji `[project.scripts]`: `py-walidator = "py_walidator.validator:main"`.
2. Zbuduj paczkę poleceniem `python -m build` (w środowisku wirtualnym `.venv`).
3. Zainstaluj wygenerowany plik `.whl` w czystym `venv` (lub trybie edytowalnym) i sprawdź działanie polecenia `py-walidator Merito2026`.

## Kryteria akceptacji
- W katalogu `projekty_startowe/py_walidator/dist/` powstają pliki `.whl` oraz `.tar.gz` (pamiętaj, że `dist/` jest ignorowane przez `.gitignore`).
- Polecenie `py-walidator Merito2026` zwraca komunikat `OK` i kod wyjścia `0`, a `py-walidator slabe` zwraca kod `2`.

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Kompletny przykład `pyproject.toml` dla układu `src/` wraz z opisem każdej sekcji znajdziesz w Rozdziale 2 przewodnika.
- Jeśli `pytest` nie widzi modułu `py_walidator`, zainstaluj paczkę lokalnie przez `pip install -e .` lub uruchom testy z `PYTHONPATH=src pytest`.

</details>
