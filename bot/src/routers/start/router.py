from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from aiogram.fsm.context import FSMContext

from routers.start import service
from services import notifier


router = Router()

@router.message(CommandStart())
async def cmd_start(msg: Message, state: FSMContext):
	try:
		await service.cmd_start(msg, state)
	except:
		await notifier.error(msg.from_user.id, "Не удалось зарегистрировать нового пользователя.")