from enum import StrEnum

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class DegreeEnum(StrEnum):
    ASSOCIATE = "Associate"
    BACHELOR = "Bachelor"
    MASTER = "Master"
    DOCTORATE = "Doctorate"


class BaseStudent(BaseModel):
    model_config = ConfigDict(extra="forbid")

    first_name: str
    last_name: str
    email: EmailStr
    degree: DegreeEnum
    phone: str = Field(pattern=r"^\+7\d{10}$")
    group_id: int
