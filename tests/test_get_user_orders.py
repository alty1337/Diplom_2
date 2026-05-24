import allure

from data import AUTH_REQUIRED_MESSAGE, get_order_payload
from api_methods import send_create_order_request, send_get_user_orders_request


@allure.suite("Получение заказов пользователя")
class TestGetUserOrders:
    @allure.title("Авторизованный пользователь может получить свои заказы")
    def test_get_orders_with_authorization_success(self, registered_user, ingredient_ids):
        send_create_order_request(
            get_order_payload(ingredient_ids),
            registered_user["accessToken"],
        )

        response = send_get_user_orders_request(registered_user["accessToken"])
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert isinstance(body["orders"], list)
        assert len(body["orders"]) > 0

    @allure.title("Неавторизованный пользователь не может получить заказы")
    def test_get_orders_without_authorization_returns_error(self):
        response = send_get_user_orders_request()
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == AUTH_REQUIRED_MESSAGE
