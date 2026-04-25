from aiogram.types import ChatMemberUpdated
import httpx

from config import settings
from routers.status.schemas import StatusSchema
from services import notifier

async def blocked(event: ChatMemberUpdated):
	status = event.new_chat_member.status
	user_id = event.from_user.id
	if status == "kicked":
		async with httpx.AsyncClient(base_url=settings.INTERNAL_URL) as client:
			res = await client.delete(
				url=f"/users/{user_id}",
				headers=settings.AUTH_HEADERS,
			)
			if res.status_code == 200:
				await notifier.notify(user_id, "Пользователь заблокировал бота.")
			else:
				raise Exception()
