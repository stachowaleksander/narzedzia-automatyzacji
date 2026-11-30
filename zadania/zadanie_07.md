# Zadanie 07: Macierz budowania (Matrix) i Cache zależności

## Cel
Przyspieszenie potoku CI oraz jednoczesne przetestowanie kompatybilności aplikacji na wielu wersjach środowiska uruchomieniowego.

## Wymagania
Rozbuduj zadanie `lint-and-test-python` z pliku `.github/workflows/ci.yml` (Zadanie 05):
1. Zastosuj strategię **macierzy** (`strategy.matrix`), aby testy uruchamiały się równolegle na co najmniej dwóch wersjach Pythona: `"3.11"` oraz `"3.12"` (możesz dodać też `"3.13"`).
2. Ustaw `fail-fast: false`, aby błąd w jednej wersji nie przerywał pozostałych.
3. Włącz **cache** dla menedżera pakietów `pip` (w `actions/setup-python@v5` służy do tego parametr `cache: 'pip'` oraz `cache-dependency-path`).

## Kryteria akceptacji
- W interfejsie CI widać równoległe uruchomienie potoku dla każdej wersji Pythona z macierzy.
- Przy drugim uruchomieniu w logach widać informację o trafieniu w pamięć podręczną (*Cache restored*).

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- W `actions/setup-python@v5`:
  ```yaml
  with:
    python-version: ${{ matrix.python-version }}
    cache: 'pip'
    cache-dependency-path: projekty_startowe/py_walidator/requirements.txt
  ```
- Przykład konfiguracji `strategy.matrix` znajduje się w Rozdziale 4 przewodnika.

</details>
