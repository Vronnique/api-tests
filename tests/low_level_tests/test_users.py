from services.auth.helpers.user_helper import UserHelper


class TestUsers:
    def test_get_info_success(self, auth_api_utils_admin):
        user_helper = UserHelper(api_utils=auth_api_utils_admin)

        response = user_helper.get_me()

        # Проверка успешного получения информации зарегистрированного пользователя
        assert response.status_code == 200, (
            f"Wrong status code. \n Expected: 200 \n Actual: {response.status_code}"
        )

    def test_get_info_not_authorized(self, auth_api_utils_anonym):
        user_helper = UserHelper(api_utils=auth_api_utils_anonym)
        response = user_helper.get_me()

        # Проверка получения информации не авторизованного пользователя
        assert response.status_code == 403, (
            f"Wrong status code. \n Expected: 403 \n Actual: {response.status_code}"
        )

    def test_get_info_invalid_token(self, auth_api_utils_admin):
        user_helper = UserHelper(api_utils=auth_api_utils_admin)

        response = user_helper.get_me(headers={"Authorization": "Bearer invalid_token"})

        # Проверка получения информации зарегистрированного пользователя с невалидным токеном
        assert response.status_code == 401, (
            f"Wrong status code. \n Expected: 401 \n Actual: {response.status_code}"
        )
