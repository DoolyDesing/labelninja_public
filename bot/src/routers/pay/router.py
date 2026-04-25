from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from aiogram.fsm.context import FSMContext

from routers.start import service
from services import notifier


router = Router()

@router.message(Command("pro"))
async def cmd_pro(msg: Message, state: FSMContext):
    try:
        await service.cmd_pro(msg, state)
    except Exception:
        await notifier.error(msg.from_user.id, "Не удалось открыть подписку Pro.")