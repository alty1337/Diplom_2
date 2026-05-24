import allure

from data import INCORRECT_LOGIN_MESSAGE, INVALID_LOGIN_PAYLOAD, get_login_payload
from api_methods import send_login_user_request


@allure.suite("Логин пользователя")
class TestLoginUser:
    @allure.title("Можно залогиниться существующим пользователем")
    def test_login_existing_user_success(self, registered_user):
        response = send_login_user_request(get_login_payload(registered_user))
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["email"] == registered_user["email"]
        assert body["user"]["name"] == registered_user["name"]
        assert body["accessToken"] != ""
        assert body["refreshToken"] != ""

    @allure.title("Нельзя залогиниться с неверным логином и паролем")
    def test_login_with_incorrect_email_and_password_returns_error(self):
        response = send_login_user_request(INVALID_LOGIN_PAYLOAD)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == INCORRECT_LOGIN_MESSAGE
