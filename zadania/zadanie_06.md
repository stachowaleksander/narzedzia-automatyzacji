# Zadanie 06: Kompilacja LaTeX na serwerze i artefakt PDF

## Cel
Zrozumienie koncepcji *Docs-as-Code*: generowanie dokumentacji PDF na serwerze CI oraz publikowanie jej jako artefaktu do pobrania bez zaśmiecania repozytorium Git plikami binarnymi.

## Wymagania
1. W repozytorium znajduje się gotowy workflow `.github/workflows/build-latex.yml`, który kompiluje przewodnik i szablon sprawozdania.
2. Przeanalizuj jego działanie, a następnie **zmodyfikuj go** (lub dodaj własny krok) tak, aby:
   - kompilacja sprawozdania (`szablon_sprawozdania/main.tex`) uruchamiała się także po zmianach w katalogu `szablon_sprawozdania/**`,
   - nazwa artefaktu zawierała Twój numer albumu lub nazwę użytkownika (np. `sprawozdanie-12345-pdf`),
   - okres przechowywania artefaktu (`retention-days`) był jawnie ustawiony (np. `30`).
3. Wypełnij wstępnie treść w `szablon_sprawozdania/main.tex`, wypchnij zmiany i pobierz wygenerowany plik PDF z zakładki *Actions / Artifacts*.

## Kryteria akceptacji
- Plik `.pdf` **nie znajduje się** w repozytorium Git (jest ignorowany przez `.gitignore`).
- W zakładce *Actions* na serwerze widoczny jest zielony bieg workflow oraz artefakt z Twoim sprawozdaniem PDF do pobrania.

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Sprawdź sekcję `on.push.paths` w `.github/workflows/build-latex.yml` — jeśli używasz filtra ścieżek, upewnij się, że obejmuje `szablon_sprawozdania/**`.
- Parametr `retention-days: 30` dodaje się w sekcji `with:` akcji `actions/upload-artifact@v4`.
- Jeśli korzystasz z lokalnej instancji Forgejo, upewnij się, że w ustawieniach repozytorium masz włączoną opcję *Actions*.

</details>
