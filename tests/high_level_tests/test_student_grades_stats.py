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


def test_student_grades_stats(university_api_utils_admin):
    Logger.info("### Create group")
    university_service = UniversityService(university_api_utils_admin)
    group = GroupRequest(name=faker.unique.word())
    group_response = university_service.create_group(group_request=group)
    id_group = group_response.id

    Logger.info("### Create student")
    student = StudentRequest(
        first_name=faker.first_name(),
        last_name=faker.last_name(),
        email=faker.email(),
        degree=random.choice(list(DegreeEnum)),
        phone=faker.numerify("+7##########"),
        group_id=id_group,
    )
    student_response = university_service.create_student(student_request=student)
    id_student = student_response.id

    Logger.info("### Create teacher")
    teacher = TeacherRequest(
        first_name=faker.first_name(),
        last_name=faker.last_name(),
        subject=random.choice(list(SubjectEnum)),
    )
    teacher_response = university_service.create_teacher(teacher_request=teacher)
    id_teacher = teacher_response.id

    Logger.info("### Create grades")
    grades = []
    for _ in range(3):
        grade = GradeRequest(
            teacher_id=id_teacher, student_id=id_student, grade=random.randint(0, 5)
        )
        grade_response = university_service.create_grade(grade_request=grade)

        # Проверка соответствия данных при создании и в ответе
        assert grade_response.student_id == id_student
        assert grade_response.teacher_id == id_teacher
        assert grade_response.grade == grade.grade

        grades.append(grade_response.grade)

    Logger.info("### Get stats")
    stats_response = university_service.get_grade_stats(student_id=id_student)

    expected_count = len(grades)
    expected_min_grade = min(grades)
    expected_max_grade = max(grades)
    expected_avg_grade = sum(grades) / len(grades)

    # Проверка соответствия кол-ва созданных оценок полученному
    assert stats_response.count == expected_count, (
        f"Wrong count value. \n Expected: {expected_count} \n Received: {stats_response.count}"
    )
    # Проверка наличия мин, макс и среднего значений
    assert stats_response.min is not None
    assert stats_response.max is not None
    assert stats_response.avg is not None
    # Проверка соответствия мин значения оценки полученному
    assert stats_response.min == expected_min_grade, (
        f"Wrong min value. \n Expected: {expected_min_grade} \n Received: {stats_response.min}"
    )
    # Проверка соответствия макс значения оценки полученному
    assert stats_response.max == expected_max_grade, (
        f"Wrong max value. \n Expected: {expected_max_grade} \n Received: {stats_response.max}"
    )
    # Проверка соответствия среднего значения оценок полученному
    assert stats_response.avg == expected_avg_grade, (
        f"Wrong avg value. \n Expected: {expected_avg_grade} \n Received: {stats_response.avg}"
    )
