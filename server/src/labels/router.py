from fastapi import APIRouter, Depends, HTTPException
from database import get_session
from labels import service
from labels.exceptions import LabelNotFound
from users.utils import require_api_key
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(
	prefix="/labels",
	dependencies=[Depends(require_api_key)]
)

@router.delete("/{id}")
async def delete_label(id: int, session: AsyncSession = Depends(get_session)):
	try:
		await service.delete_label(session, id)
		await session.commit()
		return {"status": "ok"}
	except LabelNotFound:
		await session.rollback()
		raise HTTPException(status_code=404, detail=f"Этикетка не найдена.")