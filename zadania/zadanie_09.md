# Zadanie 09: Automatyczne wydanie (Release) z tagu + sumy SHA256

## Cel
Zautomatyzowanie pełnego procesu wydawniczego: nadanie tagu wersji w Git powinno samo zbudować paczkę Pythona, wygenerować PDF sprawozdania, policzyć sumy kontrolne i opublikować *Release*.

## Wymagania
1. Utwórz workflow `.github/workflows/release.yml`, który uruchamia się **wyłącznie** przy wypchnięciu tagu pasującego do wzorca `v*.*.*` (np. `v1.0.0`).
2. Workflow powinien:
   - zbudować paczkę Pythona (`.whl` i `.tar.gz`) z `projekty_startowe/py_walidator/`,
   - skompilować sprawozdanie `szablon_sprawozdania/main.pdf`,
   - wygenerować plik `SHA256SUMS.txt` dla paczek i pliku PDF,
   - utworzyć *Release* w repozytorium i dołączyć do niego wszystkie pliki wynikowe oraz `SHA256SUMS.txt`.
3. Zaktualizuj sprawozdanie, utwórz tag `v1.0.0` i wypchnij go na serwer.

## Kryteria akceptacji
- Na stronie głównej Twojego repozytorium w sekcji **Releases** pojawia się wydanie `v1.0.0` z załącznikami (`.whl`, `.tar.gz`, `main.pdf`, `SHA256SUMS.txt`).
- Pobranie plików i uruchomienie `sha256sum -c SHA256SUMS.txt` potwierdza ich integralność.

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Kompletny przykład `release.yml` z omówieniem uprawnień `contents: write` oraz akcji `softprops/action-gh-release@v2` znajdziesz w Rozdziale 5 przewodnika.

</details>
