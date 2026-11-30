# Zadanie 02: Lokalny Git Hook (`commit-msg` lub `pre-commit`)

## Cel
Zautomatyzowanie lokalnej kontroli jakości, zanim kod w ogóle trafi do historii repozytorium.

## Wymagania
1. Ponieważ katalog `.git/hooks/` nie jest wersjonowany przez Gita, utwórz w repozytorium katalog `scripts/hooks/`.
2. Napisz w nim skrypt `commit-msg` (Bash lub Python), który:
   - sprawdza, czy pierwsza linia wiadomości commita zaczyna się od jednego z dozwolonych prefiksów: `feat`, `fix`, `docs`, `ci`, `build`, `chore` (z opcjonalnym zakresem w nawiasie, np. `ci(latex): ...`),
   - w razie błędu wypisuje czytelny komunikat i przerywa commit (kod wyjścia różny od `0`).
3. *(Opcjonalnie — dodatkowo)* Dodaj skrypt `pre-commit`, który blokuje próbę zacommitowania pliku o nazwie `.env` lub pliku większego niż 2 MB.
4. Skonfiguruj lokalne repozytorium tak, aby korzystało z `scripts/hooks/` (lub skopiuj skrypt do `.git/hooks/` i udokumentuj w sprawozdaniu).

## Kryteria akceptacji
- Próba wykonania `git commit -m "poprawka"` zostaje zablokowana przez hook.
- Wykonanie `git commit -m "fix(hooks): poprawny komunikat"` przechodzi bez błędu.
- Skrypt znajduje się w repozytorium w `scripts/hooks/`.

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Git przekazuje ścieżkę do tymczasowego pliku z treścią commita jako pierwszy argument (`$1`) skryptu `commit-msg`.
- Najprostszy sposób na wersjonowanie hooków w projekcie to polecenie:
  `git config core.hooksPath scripts/hooks`
- Pamiętaj o nadaniu uprawnień wykonywania: `chmod +x scripts/hooks/commit-msg`.
- Wzór wyrażenia regularnego znajdziesz w Rozdziale 2 przewodnika.

</details>
