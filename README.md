# Narzędzia do budowy automatyzacji oprogramowania

**Uczelnia:** Uniwersytet WSB Merito we Wrocławiu  
**Prowadzący:** Przemysław Żarnecki  
**Tryb:** Praca własna przez repozytorium (wpis warunkowy / różnice programowe)

Repozytorium zawiera komplet materiałów do samodzielnego zaliczenia przedmiotu: **przewodnik po przedmiocie** (w formacie $\LaTeX$ z teorią i przykładami pod każde zadanie oraz dla najpopularniejszych platform CI/CD), **10 zadań praktycznych** z krótkimi wskazówkami, **gotowy projekt startowy w Pythonie** oraz **szablon sprawozdania**.

---

## 1. Kontakt i konsultacje

W sprawach formalnych (oceny, terminy, kwestie zaliczeniowe) podstawowym kanałem komunikacji jest poczta uczelniana oraz Microsoft Teams. W sprawach technicznych można kontaktować się również przez komunikatory:

* **E-mail uczelniany:** [przemyslaw.zarnecki@wroclaw.merito.pl](mailto:przemyslaw.zarnecki@wroclaw.merito.pl)
* **Konsultacje online:** [Rezerwacja terminu konsultacji zdalnych](https://chmura.zarnecki.org/apps/calendar/appointment/Pk86wK62KEGr) (zapisy min. 24h przed terminem)
* **Komunikatory:** Telegram: [@przemekz](https://t.me/przemekz) | Matrix: [@pzarnecki:matrix.org](https://matrix.to/#/@pzarnecki:matrix.org)

---

## 2. Struktura repozytorium (i po co jest `projekty_startowe/`?)

```text
.
├── .github/workflows/
│   └── build-latex.yml        <- Automatyczna kompilacja LaTeX na serwerze (GitHub / Forgejo)
├── przewodnik/                <- Przewodnik po przedmiocie (LaTeX: teoria + przykłady pod zadania)
│   ├── przewodnik.tex
│   └── rozdzialy/
├── zadania/                   <- 10 zadań praktycznych (opis operacyjny + wskazówki)
│   ├── README.md
│   └── zadanie_01.md .. 10.md
├── projekty_startowe/         <- Gotowa mini-aplikacja w Pythonie (nie musisz pisać kodu od zera!)
│   └── py_walidator/          <- Prosty walidator haseł z testami jednostkowymi (pytest)
├── szablon_sprawozdania/      <- Szablon Twojego sprawozdania w LaTeX
│   ├── main.tex
│   └── obrazy/
└── README.md                  <- Niniejszy plik
```

> **Dlaczego w repozytorium jest `projekty_startowe/py_walidator/`?**  
> Przedmiot dotyczy **narzędzi automatyzacji** (Git, hooki, pakowanie, testy, potoki CI/CD, Docker, wydania), a nie nauki programowania od podstaw. Katalog `projekty_startowe/` zawiera gotową, niewielką aplikację w Pythonie wraz z testami, na której będziesz budować i testować swoje potoki automatyzacji.

---

## 3. Jak pobrać gotowy przewodnik (`przewodnik.pdf`) i zacząć pracę?

W repozytorium nie przechowujemy gotowych plików `.pdf` (są w `.gitignore`) — dokumenty kompilują się automatycznie na serwerze.

### Gdzie pobrać `przewodnik.pdf`? (Nie szukaj w *Packages*!)
1. **Najprościej (bez logowania) — z zakładki Releases:**
   - Na stronie głównej repozytorium kliknij **Releases** (*Wydania*) $\rightarrow$ **`latest`** (*Aktualne materiały (PDF)*) i pobierz gotowy plik **`przewodnik.pdf`**.
2. **Alternatywnie — z zakładki Actions (Artefakty):**
   - Wejdź w zakładkę **Actions**, kliknij najnowszy **zielony** bieg workflow **Kompilacja LaTeX** i w sekcji **Artifacts** pobierz `przewodnik-pdf` (archiwum `.zip`).
   > **Uwaga o logowaniu:** Pobranie artefaktu z zakładki *Actions* może wymagać zalogowania się na konto. Jako osoba niezalogowana **nie możesz też ręcznie uruchamiać** potoków na repozytorium prowadzącego — służy ono wyłącznie do pobrania (`git clone`).

### Jak pracować z zadaniami?
1. **Sklonuj repozytorium** na swój komputer i utwórz **własne** repozytorium zdalne na wybranej platformie (np. **GitHub**, **Codeberg / Forgejo**, **GitLab** lub **Bitbucket**). Po wypchnięciu kodu (`git push`) na własne konto możesz już swobodnie uruchamiać swoje potoki CI.
2. **Przeczytaj przewodnik** (`przewodnik.pdf` z artefaktu lub kompilacja lokalna, jeśli masz TeX Live: `cd przewodnik && latexmk -pdf -interaction=nonstopmode przewodnik.tex`).
3. **Wykonuj zadania po kolei (`zadania/zadanie_01.md` – `zadanie_10.md`)** we własnym repozytorium. Najpierw przestudiuj odpowiedni rozdział przewodnika — tam znajdziesz teorię i wzorce konfiguracji.
4. **Uzupełnij sprawozdanie** w `szablon_sprawozdania/main.tex` i wyślij zmiany (`git push`). Sprawdź, czy potok CI na Twoim serwerze zapalił się na zielono i wygenerował artefakt `sprawozdanie-pdf`.

---

## 4. Zasady zaliczenia

Aby zaliczyć przedmiot, prześlij prowadzącemu (mailem lub przez Teams / Moodle):
1. **Link do Twojego repozytorium** (upewnij się, że jest publiczne lub nadaj dostęp prowadzącemu).
2. **Potwierdzenie działającej automatyzacji (CI)** — zielony status uruchomień w zakładce *Actions / Pipelines* wraz z wygenerowanym **artefaktem PDF** ze sprawozdaniem.
3. *(Opcjonalnie, jeśli wymaga tego wpis na Moodle)* Eksport sprawozdania `.pdf` pobrany z artefaktu CI.
