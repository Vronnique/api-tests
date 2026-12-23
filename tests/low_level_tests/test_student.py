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

        # Проверка успешного создания студента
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

        # Проверка создания студента с несуществующим id группы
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

        # Проверка создания студента с занятым email-адресом
        assert response.status_code == 409, (
            f"Wrong status code. \nExpected: 409 \nActual: {response.status_code}"
        )


class TestPutStudent:
    def test_update_student_success(self, university_api_utils_admin, existing_student):
        Logger.info("### Update student")
        student_helper = StudentHelper(university_api_utils_admin)
        update_student_data = {
            "first_name": existing_student.json()["first_name"],
            "last_name": faker.last_name(),
            "email": existing_student.json()["email"],
            "degree": existing_student.json()["degree"],
            "phone": faker.numerify("+7##########"),
            "group_id": existing_student.json()["group_id"],
        }
        student_id = existing_student.json()["id"]
        response = student_helper.put_student(student_id, update_student_data)

        # Проверка успешного обновления данных студента
        assert response.status_code == 200, (
            f"Wrong status code. \nExpected: 200 \nActual: {response.status_code}"
        )
        assert response.json()["last_name"] == update_student_data["last_name"]
        assert response.json()["phone"] == update_student_data["phone"]

    def test_update_student_not_authorized(
        self, university_api_utils_anonym, existing_student
    ):
        Logger.info("### Update student")
        student_helper = StudentHelper(university_api_utils_anonym)
        update_student_data = {
            "first_name": existing_student.json()["first_name"],
            "last_name": existing_student.json()["last_name"],
            "email": existing_student.json()["email"],
            "degree": existing_student.json()["degree"],
            "phone": faker.numerify("+7##########"),
            "group_id": existing_student.json()["group_id"],
        }
        id = existing_student.json()["id"]
        response = student_helper.put_student(id, update_student_data)

        # Проверка обновления данных не авторизованным пользователем
        assert response.status_code == 403, (
            f"Wrong status code. \nExpected: 403 \nActual: {response.status_code}"
        )

    def test_update_student_invalid_data(
        self, university_api_utils_admin, existing_student
    ):
        Logger.info("### Update student")
        student_helper = StudentHelper(university_api_utils_admin)
        update_student_data = {
            "first_name": existing_student.json()["first_name"],
            "last_name": existing_student.json()["last_name"],
            "email": existing_student.json()["email"],
            "degree": "Школьник",
            "phone": existing_student.json()["phone"],
            "group_id": existing_student.json()["group_id"],
        }
        id = existing_student.json()["id"]
        response = student_helper.put_student(id, update_student_data)

        # Проверка обновления данных с невалидным degree
        assert response.status_code == 422, (
            f"Wrong status code. \nExpected: 422 \nActual: {response.status_code}"
        )


class TestDeleteStudent:
    def test_delete_student_success(self, university_api_utils_admin, existing_student):
        Logger.info("### Delete student")
        student_helper = StudentHelper(university_api_utils_admin)
        response = student_helper.delete_student(existing_student.json()["id"])

        # Проверка успешного удаления студента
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

        # Проверка успешного удаления студента
        assert response_delete.status_code == 200, (
            f"Wrong status code. \nExpected: 200 \nActual: {response_delete.status_code}"
        )

        Logger.info("### Delete student again")
        response = student_helper.delete_student(response_create.json()["id"])

        # Проверка повторной попытки удаления студента
        assert response.status_code == 404, (
            f"Wrong status code. \nExpected: 404 \nActual: {response.status_code}"
        )
