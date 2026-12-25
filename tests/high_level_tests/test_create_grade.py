import random

from faker import Faker

from logger.logger import Logger
from services.university.models.base_grade import MAX_GRADE, MIN_GRADE
from services.university.models.base_student import DegreeEnum
from services.university.models.base_teacher import SubjectEnum
from services.university.models.grade_request import GradeRequest
from services.university.models.group_request import GroupRequest
from services.university.models.student_request import StudentRequest
from services.university.models.teacher_request import TeacherRequest
from services.university.university_service import UniversityService
from utils.soft_assert import soft_assert

faker = Faker()


def test_create_grade(university_api_utils_admin):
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

    Logger.info("### Create grade")
    grade = GradeRequest(
        teacher_id=id_teacher,
        student_id=id_student,
        grade=random.randint(MIN_GRADE, MAX_GRADE),
    )
    grade_response = university_service.create_grade(grade_request=grade)

    Logger.info(f"Проверка соответствия информации об оценке\n{'-' * 80}")
    with soft_assert() as check:
        check(
            grade_response.student_id == id_student,
            f"Wrong student id. Expected: {id_student}\n Received: {grade_response.student_id}",
        )
        check(
            grade_response.teacher_id == id_teacher,
            f"Wrong teacher id. Expected: {id_teacher}\n Received: {grade_response.teacher_id}",
        )
        check(
            grade_response.grade == grade.grade,
            f"Wrong grade value. Expected: {grade.grade} \n Received: {grade_response.grade}",
        )
        check(
            grade_response.id is not None,
            f"Grade id is missing. \nExpected: not None \nReceived: {grade_response.id}",
        )
