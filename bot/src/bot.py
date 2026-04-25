import logging
import asyncio

from routers.start import router as start_router
from routers.support import router as support_router
from routers.status import router as status_router
from routers.label import router as label_router
from services import setting_cmds

from loader import dp, bot

logging.basicConfig(level=logging.INFO) 



dp.include_routers(
	start_router,
	support_router,
	status_router,
	label_router
)

async def main():
	await setting_cmds(bot)
	await dp.start_polling(bot)


if __name__ == "__main__":
	try:
		asyncio.run(main())

	except Exception as e:
		print(f"Бот выключен. Ошибка: {e}!")
