from pydantic import BaseModel, ConfigDict

class UserAddSchema(BaseModel):
	model_config = ConfigDict(extra="forbid")
	id: int
	first_name: str
	last_name: str | None
	username: str | None