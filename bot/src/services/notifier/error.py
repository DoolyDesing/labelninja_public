import asyncio
from services.notifier import utils
from loader import bot
from services.notifier import text

async def error(username: str, error_text: str):
	users = await utils.get_admins()
	for user in users:
		user_id = user.get("id")
		try:
			msg = text.admin_error(username, error_text)
			await bot.send_message(user_id, msg)
			await asyncio.sleep(0.05)
		except Exception as e:
			print(f"Не удалось отправить уведомление об ошибке. Ошибка: {e}")