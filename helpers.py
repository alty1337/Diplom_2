import random
import string


def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ""
    for _ in range(length):
        random_string = random_string + random.choice(letters)
    return random_string


def get_user_data():
    unique_part = generate_random_string(10)
    return {
        "email": f"{unique_part}@example.com",
        "password": generate_random_string(10),
        "name": f"User {unique_part}",
    }
