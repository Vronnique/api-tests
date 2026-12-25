from faker import Faker

from logger.logger import Logger
from services.auth.helpers.authorization_helper import AuthorizationHelper

faker = Faker()


class TestLogin:
    def test_login_success(self, auth_api_utils_anonym, registered_user):
        auth_helper = AuthorizationHelper(api_utils=auth_api_utils_anonym)
        response = auth_helper.post_login(
            {
                "username": registered_user["username"],
                "password": registered_user["password"],
            }
        )

        Logger.info(f'Проверка успешного логина\n{'-' * 80}')
        assert response.status_code == 200, (
            f"Wrong status code. \n Expected: 200 \n Actual: {response.status_code}"
        )

        Logger.info(f'Проверка наличия токена в ответе\n{'-' * 80}')
        body = response.json()
        assert "access_token" in body, (
            f"Missing access token in response. Received: {body}"
        )

    def test_login_invalid_password(self, auth_api_utils_anonym, registered_user):
        auth_helper = AuthorizationHelper(api_utils=auth_api_utils_anonym)
        response = auth_helper.post_login(
            {
                "username": registered_user["username"],
                "password": faker.password(),
            }
        )

        Logger.info(f'Проверка логина с неправильным паролем\n{'-' * 80}')
        assert response.status_code == 401, (
            f"Wrong status code. \n Expected: 401 \n Actual: {response.status_code}"
        )

    def test_login_empty_username(self, auth_api_utils_anonym, registered_user):
        auth_helper = AuthorizationHelper(api_utils=auth_api_utils_anonym)
        response = auth_helper.post_login(
            {
                "password": registered_user["password"],
            }
        )

        Logger.info(f'Проверка логина без юзернейма\n{'-' * 80}')
        assert response.status_code == 422, (
            f"Wrong status code. \n Expected: 422 \n Actual: {response.status_code}"
        )
