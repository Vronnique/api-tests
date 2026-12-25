import random

from faker import Faker

from logger.logger import Logger
from services.university.models.base_student import DegreeEnum
from services.university.models.base_teacher import SubjectEnum
from services.university.models.grade_request import GradeRequest
from services.university.models.group_request import GroupRequest
from services.university.models.student_request import StudentRequest
from services.university.models.teacher_request import TeacherRequest
from services.university.university_service import UniversityService
from utils.soft_assert import soft_assert

faker = Faker()


def test_grade_stats_isolation(university_api_utils_admin):
    Logger.info("### Create group")
    university_service = UniversityService(university_api_utils_admin)
    group = GroupRequest(name=faker.unique.word())
    group_response = university_service.create_group(group_request=group)
    id_group = group_response.id

    Logger.info("### Create teacher")
    teacher = TeacherRequest(
        first_name=faker.first_name(),
        last_name=faker.last_name(),
        subject=random.choice(list(SubjectEnum)),
    )
    teacher_response = university_service.create_teacher(teacher_request=teacher)
    id_teacher = teacher_response.id

    Logger.info("### Create student 1")
    student_1 = StudentRequest(
        first_name=faker.first_name(),
        last_name=faker.last_name(),
        email=faker.email(),
        degree=random.choice(list(DegreeEnum)),
        phone=faker.numerify("+7##########"),
        group_id=id_group,
    )
    student_1_response = university_service.create_student(student_request=student_1)
    id_1 = student_1_response.id

    Logger.info("### Create student 2")
    student_2 = StudentRequest(
        first_name=faker.first_name(),
        last_name=faker.last_name(),
        email=faker.email(),
        degree=random.choice(list(DegreeEnum)),
        phone=faker.numerify("+7##########"),
        group_id=id_group,
    )
    student_2_response = university_service.create_student(student_request=student_2)
    id_2 = student_2_response.id

    Logger.info("### Create grades for student 1")
    grades_1 = [2, 4, 5]
    for value in grades_1:
        grade = GradeRequest(teacher_id=id_teacher, student_id=id_1, grade=value)
        university_service.create_grade(grade_request=grade)

    Logger.info("### Get stats for student 1")
    stats_response_1 = university_service.get_grade_stats(student_id=id_1)
    # Оставляю здесь конкретные значения чтобы наглядно показать что ожидаем разные результаты
    expected_stats_1 = {"count": 3, "min": 2, "max": 5, "avg": 3.6666666666666665}

    Logger.info(f"Проверка корректности значений статистики студента 1\n{'-' * 80}")
    with soft_assert() as check:
        check(
            stats_response_1.count == expected_stats_1["count"],
            f"Wrong count value. \nExpected: {expected_stats_1['count']} \nReceived: {stats_response_1.count}",
        )
        check(
            stats_response_1.min == expected_stats_1["min"],
            f"Wrong min value. \nExpected: {expected_stats_1['min']} \nReceived: {stats_response_1.min}",
        )
        check(
            stats_response_1.max == expected_stats_1["max"],
            f"Wrong max value. \nExpected: {expected_stats_1['max']} \nReceived: {stats_response_1.max}",
        )
        check(
            stats_response_1.avg == expected_stats_1["avg"],
            f"Wrong avg value. \nExpected: {expected_stats_1['avg']} \nReceived: {stats_response_1.avg}",
        )

    Logger.info("### Create grades for student 2")
    grades_2 = [3, 5]
    for value in grades_2:
        grade = GradeRequest(teacher_id=id_teacher, student_id=id_2, grade=value)
        university_service.create_grade(grade_request=grade)

    Logger.info("### Get stats for student 2")
    stats_response_2 = university_service.get_grade_stats(student_id=id_2)
    expected_stats_2 = {"count": 2, "min": 3, "max": 5, "avg": 4}

    Logger.info(f"Проверка корректности значений статистики студента 2\n{'-' * 80}")
    with soft_assert() as check:
        check(
            stats_response_2.count == expected_stats_2["count"],
            f"Wrong count value. \nExpected: {expected_stats_2['count']} \nReceived: {stats_response_2.count}",
        )
        check(
            stats_response_2.min == expected_stats_2["min"],
            f"Wrong min value. \nExpected: {expected_stats_2['min']} \nReceived: {stats_response_2.min}",
        )
        check(
            stats_response_2.max == expected_stats_2["max"],
            f"Wrong max value. \nExpected: {expected_stats_2['max']} \nReceived: {stats_response_2.max}",
        )
        check(
            stats_response_2.avg == expected_stats_2["avg"],
            f"Wrong avg value. \nExpected: {expected_stats_2['avg']} \nReceived: {stats_response_2.avg}",
        )
