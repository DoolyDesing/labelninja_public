from enum import Enum

class StatusEnum(str, Enum):
	active = "active"
	blocked = "blocked"
	pending = "pending" #Есть в базе, но ещё не взаимодействовал
	inactive = "inactive" #Давно не взаимодействовал

class RoleEnum(str, Enum):
	admin = "admin"
	user = "user"