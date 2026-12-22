import pytest
from utils import is_strong_password


@pytest.mark.parametrize(
    "password",
    [
        "Abcdef12",
        "StrongPass9!",
        "pass word1A",
    ],
)
def test_strong_passwords(password):
    assert is_strong_password(password) is True


@pytest.mark.parametrize(
    "password",
    [
        "",
        "Ab1",
        "Abcdef1",
    ],
)
def test_too_short(password):
    assert is_strong_password(password) is False


@pytest.mark.parametrize(
    "password",
    [
        "Abcdefgh",
        "ALLUPPERCASE",
    ],
)
def test_missing_number(password):
    assert is_strong_password(password) is False


@pytest.mark.parametrize(
    "password",
    [
        "abcdef12",
        "12345678",
    ],
)
def test_missing_uppercase(password):
    assert is_strong_password(password) is False


@pytest.mark.parametrize(
    "password",
    [
        "abcdefgh",
        "        ",
    ],
)
def test_missing_number_and_uppercase(password):
    assert is_strong_password(password) is False
