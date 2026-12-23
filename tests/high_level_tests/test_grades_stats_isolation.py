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

    assert id_1 != id_2

    Logger.info("### Create grades for student 1")
    grades = []
    for _ in range(3):
        grade = GradeRequest(
            teacher_id=id_teacher, student_id=id_1, grade=random.randint(0, 5)
        )
        grade_response = university_service.create_grade(grade_request=grade)

        # Проверка соответствия данных при создании и в ответе
        assert grade_response.student_id == id_1
        assert grade_response.teacher_id == id_teacher
        assert grade_response.grade == grade.grade

        grades.append(grade_response.grade)

    Logger.info("### Get stats for student 1")
    stats_response_1 = university_service.get_grade_stats(student_id=id_1)

    expected_count_student_1 = len(grades)
    expected_min_grade = min(grades)
    expected_max_grade = max(grades)
    expected_avg_grade = sum(grades) / len(grades)

    # Проверка соответствия кол-ва созданных оценок студента 1 полученному
    assert stats_response_1.count == expected_count_student_1, (
        f"Wrong count value. \n Expected: {expected_count_student_1} \n Received: {stats_response_1.count}"
    )
    # Проверка наличия мин, макс и среднего значений
    assert stats_response_1.min is not None
    assert stats_response_1.max is not None
    assert stats_response_1.avg is not None
    # Проверка соответствия мин значения оценки студента 1 полученному
    assert stats_response_1.min == expected_min_grade, (
        f"Wrong min value. \n Expected: {expected_min_grade} \n Received: {stats_response_1.min}"
    )
    # Проверка соответствия макс значения оценки студента 1 полученному
    assert stats_response_1.max == expected_max_grade, (
        f"Wrong max value. \n Expected: {expected_max_grade} \n Received: {stats_response_1.max}"
    )
    # Проверка соответствия среднего значения оценок студента 1 полученному
    assert stats_response_1.avg == expected_avg_grade, (
        f"Wrong avg value. \n Expected: {expected_avg_grade} \n Received: {stats_response_1.avg}"
    )

    Logger.info("### Get stats for student 2")
    stats_response_2 = university_service.get_grade_stats(student_id=id_2)

    expected_count_student_2 = 0

    # Проверка отсутствия количества оценок у студента 2
    assert stats_response_2.count == expected_count_student_2, (
        f"Wrong count value. \n Expected: {expected_count_student_2} \n Received: {stats_response_2.count}"
    )
    # Проверка отсутствия мин, макс и среднего значений
    assert stats_response_2.min is None
    assert stats_response_2.max is None
    assert stats_response_2.avg is None
