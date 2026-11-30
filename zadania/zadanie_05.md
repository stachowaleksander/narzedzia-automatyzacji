# Zadanie 05: Pierwszy potok CI (testy automatyczne na serwerze)

## Cel
Przeniesienie weryfikacji z Zadań 03 i 04 na serwer CI, aby każdy `push` oraz `Pull Request` był automatycznie sprawdzany.

## Wymagania
1. Utwórz nowy plik workflow w `.github/workflows/ci.yml` (działa zarówno na GitHub Actions, jak i na Forgejo Actions; jeśli korzystasz wyłącznie z GitLab CI, użyj `.gitlab-ci.yml`).
2. Skonfiguruj dwa zadania (*jobs*):
   - `build-and-test-c`: buduje i testuje `projekty_startowe/c_kalkulator` za pomocą `make all test`.
   - `lint-and-test-python`: instaluje zależności z `projekty_startowe/py_walidator/requirements.txt`, uruchamia `ruff check` oraz `pytest`.
3. Ustaw wyzwalacze na `push` (gałąź `main`) oraz `pull_request`.

## Kryteria akceptacji
- Po wysłaniu zmian na serwer potok uruchamia się automatycznie i kończy zielonym statusem.
- W logach uruchomienia widać wynik działania `ruff` oraz `pytest` i testu programu w C.

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Na GitHub/Forgejo użyj `actions/checkout@v4` oraz `actions/setup-python@v5`.
- Zwróć uwagę na ścieżki: `pytest projekty_startowe/py_walidator` lub ustawienie `defaults.run.working-directory: projekty_startowe/py_walidator`.
- Przykładowy plik `.github/workflows/ci.yml` znajduje się w Rozdziale 4 przewodnika.

</details>
