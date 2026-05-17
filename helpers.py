import random
import string

import requests

from urls import INGREDIENTS_URL, LOGIN_USER_URL, REGISTER_USER_URL, USER_URL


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


def send_create_user_request(payload):
    return requests.post(REGISTER_USER_URL, json=payload)


def send_login_user_request(payload):
    return requests.post(LOGIN_USER_URL, json=payload)


def delete_user(token):
    return requests.delete(USER_URL, headers={"Authorization": token})


def get_ingredient_ids(count=2):
    response = requests.get(INGREDIENTS_URL)
    response.raise_for_status()
    return [ingredient["_id"] for ingredient in response.json()["data"][:count]]
