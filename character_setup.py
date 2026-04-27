import random
import string


def setup_characters(use_uppercase, use_numbers, use_symbols):
    characters = string.ascii_lowercase
    password = []

    if use_uppercase:
        password.append(random.choice(string.ascii_uppercase))
        characters += string.ascii_uppercase

    if use_numbers:
        password.append(random.choice(string.digits))
        characters += string.digits

    if use_symbols:
        password.append(random.choice(string.punctuation))
        characters += string.punctuation

    return characters, password