# Narzędzia do budowy automatyzacji oprogramowania

**Uczelnia:** Uniwersytet WSB Merito we Wrocławiu  
**Prowadzący:** Przemysław Żarnecki  
**Tryb:** Praca własna przez repozytorium (wpis warunkowy / różnice programowe)

Repozytorium zawiera komplet materiałów do samodzielnego zaliczenia przedmiotu: **przewodnik po przedmiocie** (w formacie $\LaTeX$ z przykładami dla najpopularniejszych platform CI/CD), **10 zadań praktycznych** z podpowiedziami, **projekty startowe** oraz **szablon sprawozdania**.

---

## 1. Kontakt i konsultacje

W sprawach formalnych (oceny, terminy, kwestie zaliczeniowe) podstawowym kanałem komunikacji jest poczta uczelniana oraz Microsoft Teams. W sprawach technicznych można kontaktować się również przez komunikatory:

* **E-mail uczelniany:** [przemyslaw.zarnecki@wroclaw.merito.pl](mailto:przemyslaw.zarnecki@wroclaw.merito.pl)
* **Konsultacje online:** [Rezerwacja terminu konsultacji zdalnych](https://chmura.zarnecki.org/apps/calendar/appointment/Pk86wK62KEGr) (zapisy min. 24h przed terminem)
* **Komunikatory:** Telegram: [@przemekz](https://t.me/przemekz) | Matrix: [@pzarnecki:matrix.org](https://matrix.to/#/@pzarnecki:matrix.org)

---

## 2. Struktura repozytorium

```text
.
├── .github/workflows/
│   └── build-latex.yml        <- Automatyczna kompilacja LaTeX na serwerze (GitHub / Forgejo)
├── przewodnik/                <- Klasyczny przewodnik po przedmiocie (LaTeX + przykłady)
│   ├── przewodnik.tex         <- Plik główny przewodnika
│   └── rozdzialy/             <- Rozdziały tematyczne (Git, Make, CI/CD, platformy)
├── zadania/                   <- 10 zadań praktycznych do wykonania + podpowiedzi
│   ├── README.md              <- Lista kontrolna i zasady realizacji zadań
│   └── zadanie_01.md .. 10.md <- Treść i wskazówki do każdego zadania
├── projekty_startowe/         <- Gotowy kod pomocniczy do zadań z budowania i testów
│   ├── c_kalkulator/          <- Prosty projekt w C (do Makefile, Release)
│   └── py_walidator/          <- Prosty moduł Python + testy (do CI, Matrix, Docker)
├── szablon_sprawozdania/      <- Szablon Twojego sprawozdania w LaTeX
│   ├── main.tex
│   └── Makefile
├── Makefile                   <- Lokalna kompilacja dokumentów (make guide / make report)
└── README.md                  <- Niniejszy plik
```

---

## 3. Jak zacząć (krok po kroku)

1. **Sklonuj repozytorium** na swój komputer i utwórz własne repozytorium zdalne na wybranej platformie (np. **GitHub**, **Codeberg / Forgejo**, **GitLab** lub **Bitbucket**).
2. **Przeczytaj przewodnik** (`przewodnik/`):
   * **Na serwerze (bez instalowania LaTeX-a):** Wejdź w zakładkę **Actions** w tym repozytorium (lub we własnym fork-u/kopii po `git push`) i pobierz gotowy plik `przewodnik.pdf` z sekcji **Artifacts**.
   * **Lokalnie:** Jeśli masz zainstalowany pakiet TeX Live (`pdflatex` + `latexmk` + `polski`), uruchom:
     ```bash
     make guide
     ```
3. **Wykonuj zadania po kolei (`zadania/zadanie_01.md` – `zadanie_10.md`)** we własnym repozytorium. Każde zadanie posiada sekcję z podpowiedziami — korzystaj z nich spokojnie, gdy utkniesz.
4. **Uzupełnij sprawozdanie** w `szablon_sprawozdania/main.tex` i wyślij zmiany (`git push`). Sprawdź, czy potok CI na Twoim serwerze zapalił się na zielono i wygenerował artefakt PDF.

---

## 4. Zasady zaliczenia

Aby zaliczyć przedmiot, prześlij prowadzącemu (mailem lub przez Teams / Moodle):
1. **Link do Twojego repozytorium** (upewnij się, że jest publiczne lub nadaj dostęp prowadzącemu).
2. **Potwierdzenie działającej automatyzacji (CI)** — zielony status uruchomień w zakładce *Actions / Pipelines* wraz z wygenerowanym **artefaktem PDF** ze sprawozdaniem.
3. *(Opcjonalnie, jeśli wymaga tego wpis na Moodle)* Eksport sprawozdania `.pdf` pobrany właśnie z artefaktu CI.
