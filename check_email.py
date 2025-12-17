import re

pattern = re.compile(r"^[a-zA-Z]+(\.[a-zA-Z0-9]+)*@[a-zA-Z0-9]+(\.[a-zA-Z]{2,})+$")

def is_valid_email(email: str) -> bool:
    if email is None:
        return False
    email = email.strip()
    return bool(pattern.match(email))