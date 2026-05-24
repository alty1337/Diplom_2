import allure
import requests

from urls import INGREDIENTS_URL, LOGIN_USER_URL, ORDERS_URL, REGISTER_USER_URL, USER_URL


@allure.step("Отправить POST-запрос на создание пользователя")
def send_create_user_request(payload):
    return requests.post(REGISTER_USER_URL, json=payload)


@allure.step("Отправить POST-запрос на авторизацию пользователя")
def send_login_user_request(payload):
    return requests.post(LOGIN_USER_URL, json=payload)


@allure.step("Отправить DELETE-запрос на удаление пользователя")
def delete_user(token):
    return requests.delete(USER_URL, headers={"Authorization": token})


@allure.step("Отправить GET-запрос на получение id ингредиентов")
def get_ingredient_ids(count=2):
    response = requests.get(INGREDIENTS_URL)
    response.raise_for_status()
    return [ingredient["_id"] for ingredient in response.json()["data"][:count]]


@allure.step("Отправить POST-запрос на создание заказа")
def send_create_order_request(payload, token=None):
    headers = {"Authorization": token} if token else None
    return requests.post(ORDERS_URL, json=payload, headers=headers)


@allure.step("Отправить GET-запрос на получение заказов пользователя")
def send_get_user_orders_request(token=None):
    headers = {"Authorization": token} if token else None
    return requests.get(ORDERS_URL, headers=headers)


@allure.step("Отправить PATCH-запрос на изменение данных пользователя")
def send_update_user_request(payload, token=None):
    headers = {"Authorization": token} if token else None
    return requests.patch(USER_URL, json=payload, headers=headers)
