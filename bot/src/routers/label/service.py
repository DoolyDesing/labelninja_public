from io import BytesIO
from aiogram.types import Message, CallbackQuery, BufferedInputFile
from aiogram.fsm.context import FSMContext
import httpx
from config import settings
import keyboards.reply as reply_keyboards 
import keyboards.inline as inline_keyboards
from routers.label.schemas import LabelSchema, StylesSchema
from routers.label import states
from routers.label import text
import json
import requests

from services import notifier


async def label(msg: Message, state: FSMContext):
	await state.clear()
	await msg.delete()
	await msg.answer(text=text.topic)
	await state.set_state(state=states.labelData.topic)
	
async def topic(msg: Message, state: FSMContext):
	await state.update_data(topic=msg.text)
	await msg.answer(text=text.barcode)
	await state.set_state(state=states.labelData.barcode)

async def barcode(msg: Message, state: FSMContext):
	if not msg.text.isdigit():
		await msg.answer(text=text.barcode_retry)
		return
	await state.update_data(barcode=msg.text)

	data = await state.get_data()
	topic = data.get("topic")
	barcode = data.get("barcode")

	await msg.answer(f"📌 Наименование: {topic}\n🔢 Баркод: {barcode}\n❓ Всё верно?", reply_markup=inline_keyboards.confirm)
	await state.set_state(state=states.labelData.confirm)

async def confirm_no(callback: CallbackQuery, state: FSMContext):
	await callback.answer()
	await callback.message.delete()
	await callback.message.answer(text=text.restart)
	await state.set_state(states.labelData.topic)

async def confirm_yes(callback: CallbackQuery, state: FSMContext):
	await callback.answer()
	await callback.message.delete()
	data = await state.get_data()
	topic = data.get("topic")
	barcode = data.get("barcode")
	await callback.message.answer(
		text=text.open_editor, 
		reply_markup=reply_keyboards.open_editor(topic=topic, barcode=barcode)
	)
	await state.clear()

async def create_label(msg: Message, state: FSMContext):
	user_id = msg.from_user.id
	web_data = json.loads(msg.web_app_data.data)
	await state.clear()
	if msg.web_app_data:
		label = LabelSchema.model_validate(web_data)
		async with httpx.AsyncClient(base_url=settings.INTERNAL_URL) as client:
			res = await client.post(
				url=f"/users/{user_id}/labels",
				json=label.model_dump(),
				headers=settings.AUTH_HEADERS,
			)
		status_code = res.status_code
		if status_code == 200:
			label_buf = BytesIO(res.content)
			label_buf.seek(0)
			label_file = BufferedInputFile(label_buf.getvalue(), filename="label.pdf")
			await msg.answer_document(document=label_file)
			await notifier.notify(user_id, "Пользователь создал этикетку.")
		elif status_code == 404:
			await msg.answer(text=text.label_fail)
		else:
			raise Exception()
