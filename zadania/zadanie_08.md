# Zadanie 08: Wieloetapowy `Dockerfile` dla aplikacji Python w CI

## Cel
Zamknięcie aplikacji oraz jej budowania w kontenerze Docker (niezależność od środowiska hosta) oraz minimalizacja rozmiaru obrazu końcowego.

## Wymagania
1. W katalogu `projekty_startowe/py_walidator/` utwórz **wieloetapowy** `Dockerfile`:
   - Etap 1 (`builder`): bazuje na `python:3.12-slim`, instaluje `build`, kopiuje `pyproject.toml` i `src/` oraz buduje paczkę `.whl` (`python -m build --wheel`).
   - Etap 2 (finalny): bazuje na świeżym `python:3.12-slim`, kopiuje wyłącznie wygenerowany plik `.whl` z etapu `builder`, instaluje go przez `pip install --no-cache-dir /wheels/*.whl` i ustawia `ENTRYPOINT ["py-walidator"]`.
2. Dodaj do swojego potoku CI (`.github/workflows/ci.yml`) krok, który:
   - buduje obraz Dockera (`docker build -t py-walidator:ci projekty_startowe/py_walidator`),
   - uruchamia kontener testowo (`docker run --rm py-walidator:ci Merito2026!`) i sprawdza kod wyjścia `0`.

## Kryteria akceptacji
- Obraz buduje się i przechodzi test uruchomienia kontenera w CI (lub lokalnie, jeśli runner nie obsługuje Dockera w kontenerze).
- Polecenie `docker run --rm py-walidator:ci Merito2026!` wypisuje `OK: hasło spełnia wymagania.`.

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Kompletny wzór wieloetapowego `Dockerfile` dla Pythona z wyjaśnieniem każdej linii znajduje się w Rozdziale 3 przewodnika.
- Jeśli korzystasz z własnego runnera Forgejo bez demona Docker (DinD), przetestuj obraz lokalnie i dołącz wynik do sprawozdania.

</details>
