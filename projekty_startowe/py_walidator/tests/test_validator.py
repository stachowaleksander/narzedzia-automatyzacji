from py_walidator.validator import is_valid_password


def test_valid_password():
    assert is_valid_password("Merito2026!") is True


def test_too_short():
    assert is_valid_password("Ab1") is False


def test_missing_digit():
    assert is_valid_password("TylkoLitery") is False


def test_missing_uppercase():
    assert is_valid_password("malelitery123") is False

    
def test_missing_special_char():
    assert is_valid_password("Merito2026") is False
