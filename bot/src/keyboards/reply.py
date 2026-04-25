from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, WebAppInfo

def open_editor(topic: str, barcode: str):
	print(barcode)
	topic = topic.replace(" ", "+")
	url = f"https://labelninja.ru/editor/?topic={topic}&barcode={barcode}"
	keyboard = ReplyKeyboardMarkup(keyboard=[
		[ KeyboardButton(text="🛠️ Открыть редактор", web_app=WebAppInfo(url=url)) ]
	], resize_keyboard=True, one_time_keyboard=True)
	return keyboard

