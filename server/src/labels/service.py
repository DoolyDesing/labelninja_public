from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from labels.exceptions import LabelNotFound
from labels.models import LabelsModel

async def delete_label(session: AsyncSession, id: int):
	stmt = select(LabelsModel).where(LabelsModel.id == id)
	label = await session.scalar(stmt)
	if not label:
		raise LabelNotFound()
	await session.delete(label)