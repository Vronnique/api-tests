from faker import Faker

from logger.logger import Logger
from services.auth.auth_service import AuthService
from services.auth.models.login_request import LoginRequest
from services.auth.models.register_request import RegisterRequest
from utils.soft_assert import soft_assert

faker = Faker()


class TestAuth:
    def test_login_response(self, auth_api_utils_anonym):
        Logger.info("### Register user")
        auth_service = AuthService(auth_api_utils_anonym)
        password = faker.password()
        register_data = RegisterRequest(
            username=faker.user_name(),
            password=password,
            password_repeat=password,
            email=faker.email(),
        )
        auth_service.register_user(register_data)

        Logger.info("### Login user")
        login_data = LoginRequest(
            username=register_data.username, password=register_data.password
        )
        login_response = auth_service.login_user(login_data)

        Logger.info(f"Проверка наличия токена и корректности типа токена\n{'-' * 80}")
        with soft_assert() as check:
            check(
                login_response.access_token,
                f"Missing access token in login response. \nReceived: {login_response}",
            )
            check(
                login_response.token_type == "Bearer",
                f'Wrong token type. \n Expected: "Bearer" \n Received "{login_response.token_type}"',
            )

    def test_get_info(self, auth_api_utils_anonym):
        Logger.info("### Register user")
        auth_service = AuthService(auth_api_utils_anonym)
        password = faker.password()
        register_data = RegisterRequest(
            username=faker.user_name(),
            password=password,
            password_repeat=password,
            email=faker.email(),
        )
        auth_service.register_user(register_data)

        Logger.info("### Login user")
        login_data = LoginRequest(
            username=register_data.username, password=register_data.password
        )
        login_response = auth_service.login_user(login_data)

        Logger.info("### Get user info")
        user_response = auth_service.get_user(login_response.access_token)

        Logger.info(f"Проверка корректности данных пользователя\n{'-' * 80}")
        with soft_assert() as check:
            check(
                user_response.username == register_data.username,
                f"Data does not match. \n"
                f"Expected: {register_data.username} \n"
                f"Received: {user_response.username} \n",
            )
            check(
                user_response.email == register_data.email,
                f"Data does not match. \n"
                f"Expected: {register_data.email} \n"
                f"Received: {user_response.email} \n",
            )

    def test_auth_different_users(self, auth_api_utils_anonym):
        auth_service = AuthService(auth_api_utils_anonym)

        Logger.info("### Register user №1")
        password_1 = faker.password()
        register_data_1 = RegisterRequest(
            username=faker.user_name(),
            password=password_1,
            password_repeat=password_1,
            email=faker.email(),
        )
        auth_service.register_user(register_data_1)

        Logger.info("### Register user №2")
        password_2 = faker.password()
        register_data_2 = RegisterRequest(
            username=faker.user_name(),
            password=password_2,
            password_repeat=password_2,
            email=faker.email(),
        )
        auth_service.register_user(register_data_2)

        Logger.info("### Login user №1")
        login_data_1 = LoginRequest(
            username=register_data_1.username,
            password=register_data_1.password,
        )
        login_response_1 = auth_service.login_user(login_data_1)
        token_1 = login_response_1.access_token

        Logger.info("### Login user №2")
        login_data_2 = LoginRequest(
            username=register_data_2.username,
            password=register_data_2.password,
        )
        login_response_2 = auth_service.login_user(login_data_2)
        token_2 = login_response_2.access_token

        Logger.info("### Get user 1 info")
        user1 = auth_service.get_user(token_1)

        Logger.info("### Get user 2 info")
        user2 = auth_service.get_user(token_2)

        Logger.info(f"Проверка различия id двух разных пользователей\n{'-' * 80}")
        assert user1.id != user2.id, (
            f"Users id must be different. \n"
            f"Expected: id_1 != id_2 \n"
            f"Received: id_1={user1.id}, id_2={user2.id}"
        )
