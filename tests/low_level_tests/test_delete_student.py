import random

from faker import Faker

from logger.logger import Logger
from services.university.helpers.student_helper import StudentHelper
from services.university.models.base_student import DegreeEnum

faker = Faker()


class TestDeleteStudent:
    def test_delete_student_success(self, university_api_utils_admin, existing_student):
        Logger.info("### Delete student")
        student_helper = StudentHelper(university_api_utils_admin)
        response = student_helper.delete_student(existing_student.json()["id"])

        Logger.info(f"Проверка успешного удаления студента\n{'-' * 80}")
        assert response.status_code == 200, (
            f"Wrong status code. \nExpected: 200 \nActual: {response.status_code}"
        )

    def test_delete_student_twice(self, university_api_utils_admin, existing_group):
        Logger.info("### Create student")
        student_helper = StudentHelper(university_api_utils_admin)
        student_data = {
            "first_name": faker.first_name(),
            "last_name": faker.last_name(),
            "email": faker.email(),
            "degree": random.choice(list(DegreeEnum)),
            "phone": faker.numerify("+7##########"),
            "group_id": existing_group,
        }
        response_create = student_helper.post_student(student_data)

        Logger.info("### Delete student")
        response_delete = student_helper.delete_student(response_create.json()["id"])

        Logger.info(f"Проверка успешного удаления студента\n{'-' * 80}")
        assert response_delete.status_code == 200, (
            f"Wrong status code. \nExpected: 200 \nActual: {response_delete.status_code}"
        )

        Logger.info("### Delete student again")
        response = student_helper.delete_student(response_create.json()["id"])

        Logger.info(f"Проверка повторной попытки удаления студента\n{'-' * 80}")
        assert response.status_code == 404, (
            f"Wrong status code. \nExpected: 404 \nActual: {response.status_code}"
        )
