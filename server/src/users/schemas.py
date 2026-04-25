from pydantic import BaseModel, ConfigDict
from schemas import LabelSchema
from users.enums import RoleEnum, StatusEnum
from datetime import datetime

# ----- Схемы для пользователя -----
class IdSchema(BaseModel):
	model_config = ConfigDict(extra="forbid")
	value: int

class StatusSchema(BaseModel):
	model_config = ConfigDict(extra="forbid")
	value: StatusEnum


class RoleSchema(BaseModel):
	model_config = ConfigDict(extra="forbid")
	value: RoleEnum

class UserAddSchema(BaseModel):
	model_config = ConfigDict(extra="forbid")
	id: int
	first_name: str
	last_name: str | None
	username: str | None

class UserReadSchema(UserAddSchema):
	created_at: datetime | None = None
	updated_at: datetime | None = None
	labels: list[LabelSchema]
	status: StatusEnum
	role: str | None