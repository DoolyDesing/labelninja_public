from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from routers.support import text
from services import notifier

async def support(msg: Message, state: FSMContext):
	user_id = msg.from_user.id
	await state.clear()
	await msg.delete()
	await msg.answer(text.support)
	await notifier.notify(user_id, "Пользователь написал в поддержку.")
