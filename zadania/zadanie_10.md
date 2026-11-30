# Zadanie 10: Konfiguracja drugiej platformy CI/CD

## Cel
Przełożenie zdobytej wiedzy na inną technologię CI/CD i porównanie podejść różnych dostawców (GitHub / Forgejo vs GitLab / Bitbucket / Woodpecker / Jenkins / Cloudflare).

## Wymagania
1. Wybierz **jedną** z alternatywnych platform opisanych w Rozdziale 1 przewodnika (inną niż ta, na której uruchamiałeś zadania 05–09):
   - **GitLab CI/CD** (`.gitlab-ci.yml`),
   - **Woodpecker CI** (`.woodpecker.yml`),
   - **Bitbucket Pipelines** (`bitbucket-pipelines.yml`),
   - **Jenkins** (`Jenkinsfile`),
   - **Cloudflare Pages / Workers** (`wrangler.toml` + konfiguracja publikacji wygenerowanego PDF-a lub prostej strony z wynikami).
2. Przygotuj w repozytorium poprawny, kompletny plik konfiguracyjny dla wybranej platformy, realizujący co najmniej: uruchomienie testów (`pytest` lub `make test`) oraz kompilację LaTeX-a / archiwizację artefaktu.
3. W pliku `szablon_sprawozdania/main.tex` (w sekcji *Zadanie 10*) opisz w 4–6 zdaniach główne różnice składniowe i architektoniczne między Twoją platformą główną a wybraną drugą platformą.

## Kryteria akceptacji
- Plik konfiguracyjny dla drugiej platformy znajduje się w katalogu głównym repozytorium i ma poprawną składnię YAML/Groovy/TOML.
- *(Dodatkowo mile widziane)* Uruchomienie tego potoku na darmowym koncie wybranej platformy (np. GitLab.com, Codeberg + Woodpecker, Cloudflare Pages) i wklejenie linku/zrzutu do sprawozdania.

<details>
<summary>Podpowiedzi (kliknij, aby rozwinąć)</summary>

- Składnię YAML możesz szybko zweryfikować lokalnie np. przez `python3 -c "import yaml; yaml.safe_load(open('.gitlab-ci.yml'))"`.
- W Rozdziale 1 przewodnika znajdziesz gotowe przykłady bazowe dla każdej z wymienionych platform — dostosuj ścieżki i dodaj brakujące kroki.

</details>
