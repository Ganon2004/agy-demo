def is_strong_password(password: str) -> bool:
    """Return True if password is at least 8 characters long and contains a digit and an uppercase letter."""
    return (
        len(password) >= 8
        and any(ch.isdigit() for ch in password)
        and any(ch.isupper() for ch in password)
    )
