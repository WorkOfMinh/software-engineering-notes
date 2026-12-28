MIN_PASSWORD_LENGTH = 8


def is_valid(password: str) -> bool:
    return len(password) >= MIN_PASSWORD_LENGTH
