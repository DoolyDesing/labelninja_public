from aiogram.filters.state import StatesGroup, State

class labelData(StatesGroup):
	topic = State()
	barcode = State()
	confirm = State()