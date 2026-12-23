import random

import pytest
from faker import Faker

from logger.logger import Logger
from services.auth.auth_service import AuthService
from services.auth.helpers.authorization_helper import AuthorizationHelper
from services.auth.models.login_request import LoginRequest
from services.auth.models.register_request import RegisterRequest
from services.university.helpers.group_helper import GroupHelper
from services.university.helpers.student_helper import StudentHelper
from services.university.models.base_student import DegreeEnum
from services.university.university_service import UniversityService
from utils.api_utils import ApiUtils

faker = Faker()


@pytest.fixture(scope="function", autouse=False)
def auth_api_utils_anonym():
    api_utils = ApiUtils(url=AuthService.SERVICE_URL)
    return api_utils


@pytest.fixture(scope="function", autouse=False)
def university_api_utils_anonym():
    api_utils = ApiUtils(url=UniversityService.SERVICE_URL)
    return api_utils


@pytest.fixture(scope="function", autouse=False)
def registered_user(auth_api_utils_anonym):
    auth_helper = AuthorizationHelper(auth_api_utils_anonym)
    password = faker.password(
        length=30, special_chars=True, digits=True, upper_case=True, lower_case=True
    )
    data = {
        "username": faker.user_name(),
        "password": password,
        "password_repeat": password,
        "email": faker.email(),
    }
    auth_helper.post_register(data)
    return data


@pytest.fixture(scope="function", autouse=False)
def access_token(auth_api_utils_anonym):
    Logger.info("### Register user")
    auth_service = AuthService(auth_api_utils_anonym)
    username = faker.user_name()
    password = faker.password(
        length=30, special_chars=True, digits=True, upper_case=True, lower_case=True
    )
    auth_service.register_user(
        register_request=RegisterRequest(
            username=username,
            password=password,
            password_repeat=password,
            email=faker.email(),
        )
    )
    Logger.info("### Login user and get access token")
    login_response = auth_service.login_user(
        login_request=LoginRequest(
            username=username,
            password=password,
        )
    )
    return login_response.access_token


@pytest.fixture(scope="function", autouse=False)
def auth_api_utils_admin(access_token):
    api_utils = ApiUtils(
        url=AuthService.SERVICE_URL, headers={"Authorization": f"Bearer {access_token}"}
    )
    return api_utils


@pytest.fixture(scope="function", autouse=False)
def university_api_utils_admin(access_token):
    api_utils = ApiUtils(
        url=UniversityService.SERVICE_URL,
        headers={"Authorization": f"Bearer {access_token}"},
    )
    return api_utils


@pytest.fixture(scope="function", autouse=False)
def existing_group(university_api_utils_admin):
    Logger.info("### Create group")
    group_helper = GroupHelper(university_api_utils_admin)
    json = {"name": faker.unique.word()}
    response = group_helper.post_group(json=json)
    assert response.status_code in (200, 201), response.text
    return response.json()["id"]


@pytest.fixture(scope="function", autouse=False)
def existing_student(university_api_utils_admin, existing_group):
    Logger.info("### Create student")
    student_helper = StudentHelper(university_api_utils_admin)
    json = {
        "first_name": faker.user_name(),
        "last_name": faker.user_name(),
        "email": faker.email(),
        "degree": random.choice(list(DegreeEnum)),
        "phone": faker.numerify("+7##########"),
        "group_id": existing_group,
    }
    response = student_helper.post_student(json=json)
    assert response.status_code in (200, 201), response.text
    return response
