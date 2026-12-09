import string


def is_pangram(text: str) -> bool:
    """Report whether text contains every ASCII letter a-z, ignoring case."""
    seen = {c.lower() for c in text if c.isascii()}
    return all(letter in seen for letter in string.ascii_lowercase)
