from faker import Faker

from logger.logger import Logger
from services.auth.helpers.authorization_helper import AuthorizationHelper

faker = Faker()


class TestRegister:
    def test_register_success(self, auth_api_utils_anonym):
        auth_helper = AuthorizationHelper(api_utils=auth_api_utils_anonym)
        password = faker.password()
        response = auth_helper.post_register(
            {
                "username": faker.user_name(),
                "password": password,
                "password_repeat": password,
                "email": faker.email(),
            }
        )

        assert (
            response.status_code == 201
        ), f"Wrong status code. \n Expected: 200 \n Actual: {response.status_code}"

    def test_register_duplicate_username(self, auth_api_utils_anonym):
        auth_helper = AuthorizationHelper(api_utils=auth_api_utils_anonym)
        username = faker.user_name()

        password1 = faker.password()
        Logger.info("### Create first user")
        auth_helper.post_register(
            {
                "username": username,
                "password": password1,
                "password_repeat": password1,
                "email": faker.email(),
            }
        )

        password2 = faker.password()
        Logger.info("### Create second user with duplicate username")
        response = auth_helper.post_register(
            {
                "username": username,
                "password": password2,
                "password_repeat": password2,
                "email": faker.email(),
            }
        )

        assert (
            response.status_code == 409
        ), f"Wrong status code. \n Expected: 200 \n Actual: {response.status_code}"
