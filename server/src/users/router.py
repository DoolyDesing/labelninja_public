from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import StreamingResponse
from exceptions import UserAlreadyExists, UserNotFound
from schemas import LabelSchema
from users.enums import RoleEnum
from users.utils import require_api_key
import users.service as service
from users.schemas import RoleSchema, UserAddSchema, UserReadSchema, StatusSchema
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_session

router = APIRouter(
	prefix="/users",
	dependencies=[Depends(require_api_key)]
)

#	----- Добавить нового пользователя -----
@router.post('/')
async def add_user(user: UserAddSchema, session: AsyncSession = Depends(get_session)):
	try:
		await service.add_user(session, user)
		await session.commit()
		return {"status": "ok"}
	except UserAlreadyExists:
		await session.rollback()
		raise HTTPException(status_code=409, detail=f"Пользователь уже существует.")
	except Exception as e:
		await session.rollback()
		raise HTTPException(status_code=500, detail=f"Не удалось добавить пользователя. Ошибка: {e}")
	

# ----- Получить данные всех пользователей -----
@router.get('/', response_model=list[UserReadSchema])
async def get_users(role: Optional[RoleEnum] = Query(None), session: AsyncSession = Depends(get_session)):
	try:
		users = await service.get_users(session, role)
		return users
	except UserNotFound:
		await session.rollback()
		raise HTTPException(status_code=404, detail=f"Пользователь не найден.")
	except Exception as e:
		await session.rollback()
		raise HTTPException(status_code=500, detail=f"Не удалось получить пользователей. Ошибка: {e}")

# ----- Получить данные о конкретном пользователе -----
@router.get("/{id}", response_model=UserReadSchema)
async def get_user(id: int, session: AsyncSession = Depends(get_session)):
	try:
		user = await service.get_user(session, id)
		return user
	except UserNotFound:
		raise HTTPException(status_code=404, detail=f"Пользователь не найден.")
	except Exception as e:
		await session.rollback()
		raise HTTPException(status_code=500, detail=f"Не удалось получить пользователя. Ошибка: {e}")

# ----- Изменить роль пользователя
@router.put("/{id}")
async def update_role(id: int, role: RoleSchema, session: AsyncSession = Depends(get_session)):
	try:
		await service.update_role(session, id, role)
		await session.commit()
		return {"status": "ok"}
	except UserNotFound:
		await session.rollback()
		raise HTTPException(status_code=404, detail=f"Пользователь не найден.")
	except Exception as e:
		await session.rollback()
		raise HTTPException(status_code=500, detail=f"Не удалось обновить роль пользователя. Ошибка: {e}")

# ----- Удалить пользователя -----
@router.delete("/{id}")
async def delete_user(id: int, session: AsyncSession = Depends(get_session)):
	try:
		await service.delete_user(session, id)
		await session.commit()
		return {"status": "ok"}
	except UserNotFound:
		await session.rollback()
		raise HTTPException(status_code=404, detail=f"Пользователь не найден.")
	except Exception as e:
		await session.rollback()
		raise HTTPException(status_code=500, detail=f"Не удалось обновить статус пользователя. Ошибка: {e}")

# ----- Обновить статус пользователя -----
@router.put("/{id}/status")
async def update_status(id: int, status: StatusSchema, session: AsyncSession = Depends(get_session)):
	try:
		await service.update_status(session, id, status)
		await session.commit()
		return {"status": "ok"}
	except UserNotFound:
		await session.rollback()
		raise HTTPException(status_code=404, detail=f"Пользователь не найден.")
	except Exception as e:
		await session.rollback()
		raise HTTPException(status_code=500, detail=f"Не удалось обновить статус пользователя. Ошибка: {e}")

# ----- Обновить статус пользователя -----
@router.get("/{id}/status")
async def get_status(id: int, session: AsyncSession = Depends(get_session)):
	try:
		status = await service.get_status(session, id)
		return status
	except UserNotFound:
		await session.rollback()
		raise HTTPException(status_code=404, detail=f"Пользователь не найден.")
	except Exception as e:
		await session.rollback()
		raise HTTPException(status_code=500, detail=f"Не удалось обновить статус пользователя. Ошибка: {e}")

# ----- Создать и сохранить этикетку -----
@router.post("/{id}/labels")
async def create_label(id: int, label: LabelSchema, session: AsyncSession = Depends(get_session)):
	try:
		new_label = await service.create_label(session, id, label)
		await session.commit()
		return StreamingResponse(
			new_label,
			media_type="application/pdf",
			headers={"Content-Disposition": "attachment; filename=label.pdf"}
		)
	except UserNotFound:
		await session.rollback()
		raise HTTPException(status_code=404, detail=f"Пользователь не найден.")
	except Exception as e:
		await session.rollback()
		raise HTTPException(status_code=500, detail=f"Не удалось создать этикетку. Ошибка: {e}")

# ----- Получить данные о всех этикетках пользователя -----
@router.get("/{id}/labels")
async def get_labels(id: int, session: AsyncSession = Depends(get_session)):
	try:
		labels = await service.get_labels(session, id)
		return labels
	except Exception as e:
		await session.rollback()
		raise HTTPException(status_code=500, detail=f"Не удалось получить этикетку. Ошибка: {e}")
	