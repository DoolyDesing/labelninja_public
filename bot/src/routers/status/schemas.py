from pydantic import BaseModel, ConfigDict

from routers.status.enums import StatusEnum

class StatusSchema(BaseModel):
	model_config = ConfigDict(extra="forbid")
	value: StatusEnum