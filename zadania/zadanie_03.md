# Zadanie 03: Automatyzacja budowania z `Makefile`

## Cel
Przygotowanie powtarzalnego procesu kompilacji, testowania i pakowania prostego programu w języku C za pomocą narzędzia GNU Make.

## Wymagania
W katalogu `projekty_startowe/c_kalkulator/` znajduje się plik `main.c`.
1. Utwórz w tym katalogu plik `Makefile` zawierający co najmniej 4 cele `.PHONY`:
   - `all` — kompiluje `main.c` do pliku wykonywalnego `kalkulator` z flagami `-Wall -Wextra -O2`.
   - `test` — uruchamia `./kalkulator` dla kilku przypadków (np. `2 3` $\rightarrow$ `5`, `-4 10` $\rightarrow$ `6`) i sprawdza poprawność wyniku.
   - `package` — pakuje skompilowany program `kalkulator` do archiwum `kalkulator.tar.gz`.
   - `clean` — usuwa wygenerowany plik wykonywalny, pliki `.o` oraz archiwum `.tar.gz`.
2. Rozbuduj `main.c` o prostą obsługę przynajmniej jednej dodatkowej operacji lub parametru (np. flaga `--version`), aby przetestować przebudowanie projektu.

## Kryteria akceptacji
- Polecenie `make -C projekty_startowe/c_kalkulator all test package` wykonuje się bez błędów (kod wyjścia `0`).
- Polecenie `make -C projekty_startowe/c_kalkulator clean` przywraca katalog do stanu czystego.

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Wcięcia w `Makefile` muszą być wykonane **tabulatorem**, nie spacjami.
- Prosty test w powłoce wewnątrz `Makefile`:
  `test "$(shell ./kalkulator 2 3)" = "5"` lub `./kalkulator 2 3 | grep -qx "5"`.
- Jeśli używasz `sh` w `Makefile`, wieloliniowe instrukcje warunkowe łatwiej zapisać w jednej linii z `&&` lub jako osobny skrypt.
- Zajrzyj do Rozdziału 2 przewodnika po gotowy szkielet `Makefile`.

</details>
