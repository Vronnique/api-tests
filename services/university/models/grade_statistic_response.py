from pydantic import BaseModel, Field

from services.university.models.base_grade import MAX_GRADE, MIN_GRADE


class GradeStatisticResponse(BaseModel):
    count: int = Field(ge=0)
    min: int | None = Field(default=None, ge=MIN_GRADE, le=MAX_GRADE)
    max: int | None = Field(default=None, ge=MIN_GRADE, le=MAX_GRADE)
    avg: float | None = Field(default=None, ge=MIN_GRADE, le=MAX_GRADE)
