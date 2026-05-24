import pytest

from api_methods import delete_user, get_ingredient_ids, send_create_user_request
from helpers import get_user_data


@pytest.fixture
def registered_user():
    user_data = get_user_data()
    response = send_create_user_request(user_data)
    token = response.json()["accessToken"]

    yield {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "accessToken": token,
    }

    delete_user(token)


@pytest.fixture
def ingredient_ids():
    return get_ingredient_ids()
