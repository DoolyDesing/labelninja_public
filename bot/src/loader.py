from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from config import settings


session = AiohttpSession(proxy=settings.PROXY_URL)

bot = Bot(
    token=settings.BOT_API_KEY if not settings.DEBUG else settings.DEBUG_BOT_API_KEY,
    session=session
)

dp = Dispatcher()