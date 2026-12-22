from faker import Faker

from logger.logger import Logger
from services.auth.auth_service import AuthService
from services.auth.models.login_request import LoginRequest
from services.auth.models.register_request import RegisterRequest

faker = Faker()


def test_auth_full_cycle(auth_api_utils_anonym):
    Logger.info("### Step 1. Register user")
    auth_service = AuthService(auth_api_utils_anonym)
    password = faker.password()
    register_data = RegisterRequest(
        username=faker.user_name(),
        password=password,
        password_repeat=password,
        email=faker.email(),
    )
    auth_service.register_user(register_data)

    Logger.info("### Step 2. Login user")
    login_data = LoginRequest(
        username=register_data.username, password=register_data.password
    )
    login_response = auth_service.login_user(login_data)

    # Проверка наличия токена в ответе
    assert login_response.access_token, (
        f"Missing access token in login response. \n Received: {login_response}"
    )
    # Проверка соответствия типа токена ожидаемому
    assert login_response.token_type == "Bearer", (
        f'Wrong token type. \n Expected: "Bearer" \n Received "{login_response.token_type}"'
    )

    Logger.info("### Step 3. Get user info")

    user_response = auth_service.get_user(login_response.access_token)

    # Проверка совпадения полученных данных с зарегистрированными
    assert user_response.username == register_data.username, (
        f"Data does not match. \n"
        f"Expected: {register_data.username} \n"
        f"Received: {user_response.username} \n"
    )
    assert user_response.email == register_data.email, (
        f"Data does not match. \n"
        f"Expected: {register_data.email} \n"
        f"Received: {user_response.email} \n"
    )


def test_auth_different_users(auth_api_utils_anonym):
    auth_service = AuthService(auth_api_utils_anonym)

    Logger.info("### Step 1. Register user №1")
    password_1 = faker.password()
    register_data_1 = RegisterRequest(
        username=faker.user_name(),
        password=password_1,
        password_repeat=password_1,
        email=faker.email(),
    )
    auth_service.register_user(register_data_1)

    Logger.info("### Step 2. Register user №2")
    password_2 = faker.password()
    register_data_2 = RegisterRequest(
        username=faker.user_name(),
        password=password_2,
        password_repeat=password_2,
        email=faker.email(),
    )
    auth_service.register_user(register_data_2)

    Logger.info("### Step 3. Login user №1")
    login_data_1 = LoginRequest(
        username=register_data_1.username,
        password=register_data_1.password,
    )
    login_response_1 = auth_service.login_user(login_data_1)
    token_1 = login_response_1.access_token

    Logger.info("### Step 4. Login user №2")
    login_data_2 = LoginRequest(
        username=register_data_2.username,
        password=register_data_2.password,
    )
    login_response_2 = auth_service.login_user(login_data_2)
    token_2 = login_response_2.access_token

    # Проверка различия токенов двух разных пользователей
    assert token_1 != token_2, "Access tokens must be different."

    Logger.info("### Step 5. Get user 1 info")
    user1 = auth_service.get_user(token_1)

    Logger.info("### Step 6. Get user 2 info")
    user2 = auth_service.get_user(token_2)

    # Проверка различия id двух разных пользователей
    assert user1.id != user2.id, "Users id must be different."
