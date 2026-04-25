from aiogram.types import BotCommand

async def setting_cmds(bot):
	await bot.set_my_commands(commands=[
		BotCommand(command="label", description="Создать этикетку 🏷️"),
		BotCommand(command="support", description="Техническая поддержка 🛠️"),
		BotCommand(command="pro", description="Подписка Pro 🚀")
	])