USER_EXISTS_MESSAGE = "User already exists"
REQUIRED_FIELDS_MESSAGE = "Email, password and name are required fields"
INCORRECT_LOGIN_MESSAGE = "email or password are incorrect"
AUTH_REQUIRED_MESSAGE = "You should be authorised"
INGREDIENTS_REQUIRED_MESSAGE = "Ingredient ids must be provided"

INVALID_LOGIN_PAYLOAD = {
    "email": "wrong_user@example.com",
    "password": "wrong_password",
}

REQUIRED_USER_FIELDS = ["email", "password", "name"]

USER_FIELDS_VISIBLE_IN_RESPONSE = [
    ("email", "updated_user@example.com"),
    ("name", "Updated User"),
]

USER_FIELDS_FOR_UNAUTHORIZED_UPDATE = [
    ("email", "unauthorized_user@example.com"),
    ("password", "unauthorized_password"),
    ("name", "Unauthorized User"),
]

NEW_PASSWORD_PAYLOAD = {"password": "updated_password"}
EMPTY_ORDER_PAYLOAD = {"ingredients": []}
INVALID_INGREDIENT_HASH = "invalid_ingredient_hash"
INVALID_INGREDIENT_HASH_PAYLOAD = {"ingredients": [INVALID_INGREDIENT_HASH]}


def get_login_payload(user):
    return {
        "email": user["email"],
        "password": user["password"],
    }


def get_user_payload(user):
    return {
        "email": user["email"],
        "password": user["password"],
        "name": user["name"],
    }


def get_order_payload(ingredient_ids):
    return {"ingredients": ingredient_ids}
