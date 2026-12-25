from faker import Faker

from logger.logger import Logger
from services.university.helpers.student_helper import StudentHelper

faker = Faker()


class TestUpdateStudent:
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

        Logger.info(f"Проверка успешного обновления данных студента\n{'-' * 80}")
        assert (
            response.status_code == 200
        ), f"Wrong status code. \nExpected: 200 \nActual: {response.status_code}"
        body = response.json()
        assert body["last_name"] == update_student_data["last_name"], (
            f"Wrong last_name. \n"
            f"Expected: {update_student_data['last_name']}\n"
            f"Received: {body['last_name']}"
        )
        assert body["phone"] == update_student_data["phone"], (
            f"Wrong phone. \n"
            f"Expected: {update_student_data['phone']}"
            f"Received: {body['phone']}"
        )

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

        Logger.info(
            f"Проверка обновления данных не авторизованным пользователем\n{'-' * 80}"
        )
        assert (
            response.status_code == 403
        ), f"Wrong status code. \nExpected: 403 \nActual: {response.status_code}"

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

        Logger.info(f"Проверка обновления данных с невалидным degree\n{'-' * 80}")
        assert (
            response.status_code == 422
        ), f"Wrong status code. \nExpected: 422 \nActual: {response.status_code}"
