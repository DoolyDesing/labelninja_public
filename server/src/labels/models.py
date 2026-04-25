from sqlalchemy import BigInteger, ForeignKey, ARRAY, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.ext.mutable import MutableDict
from sqlalchemy.dialects.postgresql import JSONB
from database import Base
	
class LabelsModel(Base):
	__tablename__ = "labels"

	id: Mapped[int] = mapped_column(primary_key=True)

	user_id: Mapped[int] = mapped_column(
		BigInteger,
		ForeignKey("users.id", ondelete="CASCADE"), nullable=False
	)
	user: Mapped["UsersModel"] = relationship(back_populates="labels") # type: ignore

	size: Mapped[list[int]] = mapped_column(ARRAY(Integer), default=lambda: [58, 40])
	topic: Mapped[str]
	barcode: Mapped[str]
	extra_info: Mapped[list[str]] = mapped_column(ARRAY(String))

	styles: Mapped[dict] = mapped_column(
		MutableDict.as_mutable(JSONB),
		default=dict
	)