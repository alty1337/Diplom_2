import allure
import requests

from data import EMPTY_ORDER_PAYLOAD, INGREDIENTS_REQUIRED_MESSAGE, INVALID_INGREDIENT_HASH_PAYLOAD, get_order_payload
from urls import ORDERS_URL


@allure.suite("Создание заказа")
class TestCreateOrder:
    @allure.title("Авторизованный пользователь может создать заказ с ингредиентами")
    def test_create_order_with_authorization_and_ingredients_success(self, registered_user, ingredient_ids):
        response = requests.post(
            ORDERS_URL,
            json=get_order_payload(ingredient_ids),
            headers={"Authorization": registered_user["accessToken"]},
        )
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["order"]["number"] is not None

    @allure.title("Неавторизованный пользователь может создать заказ с ингредиентами")
    def test_create_order_without_authorization_and_with_ingredients_success(self, ingredient_ids):
        response = requests.post(ORDERS_URL, json=get_order_payload(ingredient_ids))
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["order"]["number"] is not None

    @allure.title("Авторизованный пользователь не может создать заказ без ингредиентов")
    def test_create_order_with_authorization_and_without_ingredients_returns_error(self, registered_user):
        response = requests.post(
            ORDERS_URL,
            json=EMPTY_ORDER_PAYLOAD,
            headers={"Authorization": registered_user["accessToken"]},
        )
        body = response.json()

        assert response.status_code == 400
        assert body["success"] is False
        assert body["message"] == INGREDIENTS_REQUIRED_MESSAGE

    @allure.title("Неавторизованный пользователь не может создать заказ без ингредиентов")
    def test_create_order_without_authorization_and_without_ingredients_returns_error(self):
        response = requests.post(ORDERS_URL, json=EMPTY_ORDER_PAYLOAD)
        body = response.json()

        assert response.status_code == 400
        assert body["success"] is False
        assert body["message"] == INGREDIENTS_REQUIRED_MESSAGE

    @allure.title("Нельзя создать заказ с неверным хешем ингредиента")
    def test_create_order_with_incorrect_ingredient_hash_returns_error(self):
        response = requests.post(
            ORDERS_URL,
            json=INVALID_INGREDIENT_HASH_PAYLOAD,
        )

        assert response.status_code == 500
        assert response.text != ""
