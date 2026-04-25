from sqlalchemy import BigInteger, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base
from users.enums import RoleEnum, StatusEnum 
from datetime import datetime

class UsersModel(Base):
	__tablename__ = "users"
	__mapper_args__ = {"eager_defaults": True} #после выполнения операций INSERT или UPDATE система сразу будет получать значения по умолчанию, генерируемые сервером, а не откладывать это до следующего доступа.

	id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
	first_name: Mapped[str] = mapped_column(nullable=False)
	last_name: Mapped[str | None]
	username: Mapped[str | None]
	role: Mapped[RoleEnum] = mapped_column(
		default=RoleEnum.user,
		nullable=False
	)

	labels: Mapped[list["LabelsModel"]] = relationship( #type: ignore
		back_populates="user",
		cascade="all, delete-orphan",
		passive_deletes=True,
		single_parent=True,
		lazy="selectin"
	)

	status: Mapped[StatusEnum] = mapped_column(
		default=StatusEnum.pending,
		nullable=False
	)

	created_at: Mapped[datetime] = mapped_column(
		server_default=func.now(),
		nullable=False
	)

	updated_at: Mapped[datetime] = mapped_column(
		server_default=func.now(),
		onupdate=func.now(),
		nullable=False
	)
