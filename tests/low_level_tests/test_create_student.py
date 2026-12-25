import random

from faker import Faker

from logger.logger import Logger
from services.university.helpers.student_helper import StudentHelper
from services.university.models.base_student import DegreeEnum

faker = Faker()


class TestCreateStudent:
    def test_student_create_success(self, university_api_utils_admin, existing_group):
        Logger.info("### Create student")
        student_helper = StudentHelper(university_api_utils_admin)
        response = student_helper.post_student(
            {
                "first_name": faker.first_name(),
                "last_name": faker.last_name(),
                "email": faker.email(),
                "degree": random.choice(list(DegreeEnum)),
                "phone": faker.numerify("+7##########"),
                "group_id": existing_group,
            }
        )
        Logger.info(f"Проверка успешного создания студента\n{'-' * 80}")
        assert response.status_code == 201, (
            f"Wrong status code. \nExpected: 201 \nActual: {response.status_code}"
        )

    def test_create_student_wrong_group(self, university_api_utils_admin):
        Logger.info("### Create student")
        student_helper = StudentHelper(university_api_utils_admin)
        response = student_helper.post_student(
            {
                "first_name": faker.first_name(),
                "last_name": faker.last_name(),
                "email": faker.email(),
                "degree": random.choice(list(DegreeEnum)),
                "phone": faker.numerify("+7##########"),
                "group_id": "999999",
            }
        )
        Logger.info(
            f"Проверка создания студента с несуществующим id группы\n{'-' * 80}"
        )
        assert response.status_code == 404, (
            f"Wrong status code. \nExpected: 404 \nActual: {response.status_code}"
        )

    def test_create_student_taken_email(
        self, university_api_utils_admin, existing_group
    ):
        Logger.info("### Create student 1")
        student_helper = StudentHelper(university_api_utils_admin)
        student_1_data = {
            "first_name": faker.first_name(),
            "last_name": faker.last_name(),
            "email": faker.email(),
            "degree": random.choice(list(DegreeEnum)),
            "phone": faker.numerify("+7##########"),
            "group_id": existing_group,
        }
        student_helper.post_student(student_1_data)

        Logger.info("### Create student 2")
        student_2_data = {
            "first_name": faker.first_name(),
            "last_name": faker.last_name(),
            "email": student_1_data["email"],
            "degree": random.choice(list(DegreeEnum)),
            "phone": faker.numerify("+7##########"),
            "group_id": existing_group,
        }
        response = student_helper.post_student(student_2_data)

        Logger.info(f"Проверка создания студента с занятым email-адресом\n{'-' * 80}")
        assert response.status_code == 409, (
            f"Wrong status code. \nExpected: 409 \nActual: {response.status_code}"
        )
