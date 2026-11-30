# Zadanie 09: Automatyczne wydanie (Release) z tagu + sumy SHA256

## Cel
Zautomatyzowanie pełnego procesu wydawniczego: nadanie tagu wersji w Git powinno samo zbudować paczkę binarną, wygenerować PDF, policzyć sumy kontrolne i opublikować *Release*.

## Wymagania
1. Utwórz workflow `.github/workflows/release.yml`, który uruchamia się **wyłącznie** przy wypchnięciu tagu pasującego do wzorca `v*.*.*` (np. `v1.0.0`).
2. Workflow powinien:
   - zbudować paczkę `kalkulator.tar.gz` (`make -C projekty_startowe/c_kalkulator package`),
   - skompilować sprawozdanie `szablon_sprawozdania/main.pdf`,
   - wygenerować plik `SHA256SUMS.txt` dla obu powyższych plików,
   - utworzyć *Release* w repozytorium i dołączyć do niego wszystkie 3 pliki (`kalkulator.tar.gz`, `main.pdf`, `SHA256SUMS.txt`).
3. Zaktualizuj sprawozdanie, utwórz tag `v1.0.0` i wypchnij go na serwer.

## Kryteria akceptacji
- Na stronie głównej Twojego repozytorium w sekcji **Releases** pojawia się wydanie `v1.0.0` z trzema załącznikami.
- Pobranie plików i uruchomienie `sha256sum -c SHA256SUMS.txt` potwierdza ich integralność.

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Wyzwalacz dla tagów w GitHub/Forgejo Actions:
  ```yaml
  on:
    push:
      tags:
        - "v*.*.*"
  ```
- Na GitHub Actions pamiętaj o uprawnieniach do tworzenia wydań:
  ```yaml
  permissions:
    contents: write
  ```
- Do publikacji na GitHubie możesz użyć `softprops/action-gh-release@v2` (parametr `files:`), a na Forgejo `https://code.forgejo.org/forgejo/forgejo-release` lub `curl` z `FORGEJO_TOKEN`.

</details>
