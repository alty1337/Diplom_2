import allure
import pytest

from data import (
    AUTH_REQUIRED_MESSAGE,
    NEW_PASSWORD_PAYLOAD,
    USER_FIELDS_FOR_UNAUTHORIZED_UPDATE,
    USER_FIELDS_VISIBLE_IN_RESPONSE,
)
from api_methods import send_update_user_request


@allure.suite("Изменение данных пользователя")
class TestUpdateUser:
    @allure.title("Авторизованный пользователь может изменить email и имя")
    @pytest.mark.parametrize(
        "field, value",
        USER_FIELDS_VISIBLE_IN_RESPONSE,
    )
    def test_update_user_visible_field_with_authorization_success(self, registered_user, field, value):
        response = send_update_user_request(
            {field: value},
            registered_user["accessToken"],
        )
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"][field] == value

    @allure.title("Авторизованный пользователь может изменить пароль")
    def test_update_user_password_with_authorization_success(self, registered_user):
        response = send_update_user_request(
            NEW_PASSWORD_PAYLOAD,
            registered_user["accessToken"],
        )
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True

    @allure.title("Неавторизованный пользователь не может изменить любое поле")
    @pytest.mark.parametrize(
        "field, value",
        USER_FIELDS_FOR_UNAUTHORIZED_UPDATE,
    )
    def test_update_user_field_without_authorization_returns_error(self, field, value):
        response = send_update_user_request({field: value})
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == AUTH_REQUIRED_MESSAGE
