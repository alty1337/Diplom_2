import allure
import requests

from data import AUTH_REQUIRED_MESSAGE, get_order_payload
from urls import ORDERS_URL


@allure.suite("Получение заказов пользователя")
class TestGetUserOrders:
    @allure.title("Авторизованный пользователь может получить свои заказы")
    def test_get_orders_with_authorization_success(self, registered_user, ingredient_ids):
        requests.post(
            ORDERS_URL,
            json=get_order_payload(ingredient_ids),
            headers={"Authorization": registered_user["accessToken"]},
        )

        response = requests.get(
            ORDERS_URL,
            headers={"Authorization": registered_user["accessToken"]},
        )
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert isinstance(body["orders"], list)
        assert len(body["orders"]) > 0

    @allure.title("Неавторизованный пользователь не может получить заказы")
    def test_get_orders_without_authorization_returns_error(self):
        response = requests.get(ORDERS_URL)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] is False
        assert body["message"] == AUTH_REQUIRED_MESSAGE
