from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from routers.support import service
from services import notifier

router = Router()

@router.message(Command("support"))
async def support(msg: Message, state: FSMContext):
	user_id = msg.from_user.id
	try:
		await service.support(msg, state)
	except:
		await notifier.error(user_id, "Не удалось создать обращение в поддержку")