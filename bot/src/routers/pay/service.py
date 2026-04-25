from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from src.keyboards import inline

async def cmd_pro(msg: Message, state: FSMContext):
    await msg.answer(
        '''
💎 Подписка Pro

Откройте все возможности сервиса без ограничений:
— полный доступ ко всем функциям
— быстрее и удобнее работа
— никаких лимитов

Стоимость: 400 ₽ в месяц

Нажмите «Оплатить», чтобы продолжить 🚀
''',
	reply_markup=inline.pro_payment
)