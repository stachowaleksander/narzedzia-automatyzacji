import sys


def is_valid_password(password: str) -> bool:
    """Sprawdza minimalne wymagania bezpieczeństwa hasła."""
    if len(password) < 8:
        return False
    has_digit = any(ch.isdigit() for ch in password)
    has_upper = any(ch.isupper() for ch in password)
    has_special = any(ch in "!@#$%^&*" for ch in password)
    return has_digit and has_upper and has_special


def main() -> int:
    """Prosty punkt wejścia CLI dla narzędzia py-walidator."""
    if len(sys.argv) != 2:
        print("Użycie: py-walidator <haslo>", file=sys.stderr)
        return 1
    password = sys.argv[1]
    if is_valid_password(password):
        print("OK: hasło spełnia wymagania.")
        return 0
    print("BŁĄD: hasło jest zbyt słabe.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
