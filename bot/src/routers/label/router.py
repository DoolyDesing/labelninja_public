from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from routers.label import service
from routers.label.states import labelData
import json

from services import notifier

router = Router()

@router.message(Command("label"))
async def label(msg: Message, state: FSMContext):
	await service.label(msg, state)

@router.message(labelData.topic, F.text)
async def topic(msg: Message, state: FSMContext):
	await service.topic(msg, state)

@router.message(labelData.barcode, F.text)
async def barcode(msg: Message, state: FSMContext):
	await service.barcode(msg, state)

@router.callback_query(labelData.confirm, F.data == 'no')   
async def confirm_no(callback: CallbackQuery, state: FSMContext):
	await service.confirm_no(callback, state)

@router.callback_query(labelData.confirm, F.data == 'yes')
async def confirm_yes(callback: CallbackQuery, state: FSMContext):
	await service.confirm_yes(callback, state)

@router.message()  
async def create_label(msg: Message, state: FSMContext):
	user_id = msg.from_user.id
	try:
		await service.create_label(msg, state)	
	except:
		await notifier.error(user_id, "Не удалось создать этикетку.")