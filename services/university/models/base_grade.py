from pydantic import BaseModel, ConfigDict, Field

MAX_GRADE = 5
MIN_GRADE = 0


class BaseGrade(BaseModel):
    model_config = ConfigDict(extra="forbid")

    teacher_id: int
    student_id: int
    grade: int = Field(ge=MIN_GRADE, le=MAX_GRADE)
