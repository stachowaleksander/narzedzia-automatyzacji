# Zadanie 05: Pierwszy potok CI (testy automatyczne na serwerze)

## Cel
Przeniesienie weryfikacji z Zadań 03 i 04 na serwer CI, aby każdy `push` oraz `Pull Request` był automatycznie sprawdzany.

## Wymagania
1. Utwórz nowy plik workflow w `.github/workflows/ci.yml` (działa na GitHub Actions oraz Forgejo Actions; jeśli korzystasz wyłącznie z GitLab CI, użyj `.gitlab-ci.yml`).
2. Skonfiguruj zadanie (*job*) `lint-and-test-python`, które:
   - pobiera repozytorium (`actions/checkout@v4`),
   - konfiguruje Pythona 3.12 (`actions/setup-python@v5`),
   - instaluje zależności z `projekty_startowe/py_walidator/requirements.txt` oraz lokalną paczkę (`pip install -e projekty_startowe/py_walidator`),
   - uruchamia `ruff check projekty_startowe/py_walidator`,
   - uruchamia `pytest -v projekty_startowe/py_walidator`,
   - buduje paczkę (`python -m build projekty_startowe/py_walidator`).
3. Ustaw wyzwalacze na `push` (gałąź `main`) oraz `pull_request`.

## Kryteria akceptacji
- Po wysłaniu zmian na serwer potok uruchamia się automatycznie i kończy zielonym statusem.
- W logach uruchomienia widać wynik działania `ruff`, `pytest` oraz zbudowanie plików `.whl` i `.tar.gz`.

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Możesz ustawić `defaults.run.working-directory: projekty_startowe/py_walidator`, aby nie powtarzać długich ścieżek w każdym kroku.
- Szczegółowy przykład `ci.yml` z omówieniem każdej sekcji znajdziesz w Rozdziale 1 przewodnika.

</details>
