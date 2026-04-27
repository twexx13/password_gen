import random


def build_password(length, characters, password):
    while len(password) < length:
        password.append(random.choice(characters))

    random.shuffle(password)

    return ''.join(password)