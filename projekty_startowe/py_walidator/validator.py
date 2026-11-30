def is_valid_password(password: str) -> bool:
    """Sprawdza minimalne wymagania bezpieczeństwa hasła."""
    if len(password) < 8:
        return False
    has_digit = any(ch.isdigit() for ch in password)
    has_upper = any(ch.isupper() for ch in password)
    return has_digit and has_upper
