MIN_PASSWORD_LENGTH = 8


def is_valid(password: str) -> bool:
    if len(password) < MIN_PASSWORD_LENGTH:
        return False

    if not any(char.isupper() for char in password):
        return False

    if not any(char.islower() for char in password):
        return False

    if not any(char.isdigit() for char in password):
        return False

    if any(char.isspace() for char in password):
        return False

    return True
