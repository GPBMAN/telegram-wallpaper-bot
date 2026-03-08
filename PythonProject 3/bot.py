
import aiogram
from routers import root_router


BOT_TOKEN = "8566002075:AAFnii7vedDxEkah2HWxPzfykpe8VbyOI-Y"


bot = aiogram.Bot(token=BOT_TOKEN)
dp = aiogram.Dispatcher()
dp.include_router(root_router)
