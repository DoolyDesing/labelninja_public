from aiogram import Router
from aiogram.types import ChatMemberUpdated
from routers.status import service
from services import notifier

router = Router()
@router.my_chat_member()
async def blocked(event: ChatMemberUpdated):
	user_id = event.from_user.id
	try:
		await service.blocked(event)
	except:
		await notifier.error(user_id, 'Не удалось удалить пользователя.')