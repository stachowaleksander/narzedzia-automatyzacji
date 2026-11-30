# Zadanie 08: Wieloetapowy `Dockerfile` w potoku CI

## Cel
Zamknięcie procesu budowania w kontenerze Docker (niezależność od środowiska hosta) oraz minimalizacja rozmiaru obrazu końcowego.

## Wymagania
1. W katalogu `projekty_startowe/c_kalkulator/` utwórz **wieloetapowy** `Dockerfile`:
   - Etap 1 (`builder`): bazuje na obrazie z kompilatorem (np. `gcc:13-bookworm`), kopiuje źródła i uruchamia `make all test`.
   - Etap 2 (finalny): bazuje na lekkim obrazie (np. `debian:bookworm-slim` lub `alpine`), kopiuje wyłącznie skompilowany plik `kalkulator` i ustawia `ENTRYPOINT ["/app/kalkulator"]`.
2. Dodaj do swojego potoku CI (`.github/workflows/ci.yml`) krok, który:
   - buduje obraz Dockera (`docker build -t kalkulator:ci projekty_startowe/c_kalkulator`),
   - uruchamia kontener testowo (`docker run --rm kalkulator:ci 7 8`) i sprawdza, czy wynik to `15`.

## Kryteria akceptacji
- Obraz buduje się zarówno lokalnie (jeśli masz Dockera), jak i w potoku CI na serwerze.
- Polecenie `docker run --rm kalkulator:ci 7 8` zwraca `15`.

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Przykład wieloetapowego `Dockerfile` dla projektu C znajdziesz w Rozdziale 2 przewodnika.
- Na runnerze `ubuntu-latest` w GitHub Actions narzędzie `docker` jest już preinstalowane.
- Jeśli korzystasz z własnego runnera Forgejo działającego w kontenerze bez demona Docker (DinD), możesz użyć `kaniko` lub opisać w sprawozdaniu konfigurację lokalną + zrzut z testu lokalnego.

</details>
