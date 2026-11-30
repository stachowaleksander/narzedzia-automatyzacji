# Zadanie 01: Higiena repozytorium i przepływ pracy w Git

## Cel
Przećwiczenie czystej pracy na gałęziach, porządkowania historii (`rebase`), stosowania konwencji **Conventional Commits** oraz oznaczania wersji tagami **SemVer**.

## Wymagania
1. Utwórz własne zdalne repozytorium (np. na GitHub, Codeberg/Forgejo lub GitLab) i wypchnij tam sklonowany kod startowy.
2. Utwórz nową gałąź `feature/opis-srodowiska`.
3. Na tej gałęzi uzupełnij swoje imię, nazwisko, numer albumu oraz link do repozytorium w pliku `szablon_sprawozdania/main.tex`.
4. Zapisz zmianę co najmniej dwoma logicznymi commitami zgodnymi z **Conventional Commits** (np. `docs(report): uzupełnienie danych studenta`).
5. Scal gałąź z `main` (preferowane `git rebase` przed scaleniem lub *Squash/Fast-forward merge*) i nadaj tag `v0.1.0` na gałęzi `main`.
6. Wypchnij zarówno gałąź `main`, jak i tag `v0.1.0` na serwer zdalny.

## Kryteria akceptacji
- W historii `git log --oneline --graph` widać czyste commity w konwencji Conventional Commits.
- Na serwerze zdalnym widoczny jest tag `v0.1.0`.
- W repozytorium nie ma żadnych plików tymczasowych (`.aux`, `.log`, `.pdf`).

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Tworzenie i przełączenie na gałąź: `git switch -c feature/opis-srodowiska`.
- Tworzenie tagu z opisem: `git tag -a v0.1.0 -m "Wersja startowa sprawozdania"`.
- Wypchnięcie konkretnego tagu: `git push origin v0.1.0` (sam `git push` domyślnie nie wysyła tagów!).
- Jeśli przypadkiem dodałeś plik `.pdf` lub `.log`, usuń go z indeksu bez kasowania z dysku przez `git rm --cached nazwa_pliku`.

</details>
