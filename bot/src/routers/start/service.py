from aiogram.types import Message
from aiogram.fsm.context import FSMContext
import httpx
from routers.start import text
from routers.start.schemas import UserAddSchema
from config import settings
from services import notifier

async def cmd_start(msg: Message, state: FSMContext):
	await state.clear()
	await msg.answer(text.welcome)
	user = msg.from_user
	payload = UserAddSchema(
		id = user.id,
		first_name = user.first_name,
		last_name = user.last_name,
		username = user.username
	)
	async with httpx.AsyncClient(base_url=settings.INTERNAL_URL) as client:
		res = await client.post(
			url="/users/",
			json=payload.model_dump(),
			headers=settings.AUTH_HEADERS,
		)
		if res.status_code == 200:
			await notifier.notify(msg.from_user.id, "Новый пользователь.")