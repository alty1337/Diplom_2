import allure
import pytest

from data import REQUIRED_FIELDS_MESSAGE, REQUIRED_USER_FIELDS, USER_EXISTS_MESSAGE, get_user_payload
from api_methods import delete_user, send_create_user_request
from helpers import get_user_data


@allure.suite("Создание пользователя")
class TestCreateUser:
    @allure.title("Можно создать уникального пользователя")
    def test_create_unique_user_success(self):
        user_data = get_user_data()
        response = send_create_user_request(user_data)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["email"] == user_data["email"]
        assert body["user"]["name"] == user_data["name"]
        assert body["accessToken"] != ""
        assert body["refreshToken"] != ""

        delete_user(body["accessToken"])

    @allure.title("Нельзя создать пользователя, который уже зарегистрирован")
    def test_create_existing_user_returns_error(self, registered_user):
        response = send_create_user_request(get_user_payload(registered_user))
        body = response.json()

        assert response.status_code == 403
        assert body["success"] is False
        assert body["message"] == USER_EXISTS_MESSAGE

    @allure.title("Нельзя создать пользователя без обязательного поля")
    @pytest.mark.parametrize("field", REQUIRED_USER_FIELDS)
    def test_create_user_without_required_field_returns_error(self, field):
        user_data = get_user_data()
        user_data.pop(field)

        response = send_create_user_request(user_data)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] is False
        assert body["message"] == REQUIRED_FIELDS_MESSAGE
