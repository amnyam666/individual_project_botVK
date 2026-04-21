from vkbottle.bot import Bot
from app.config import settings
from bot.middlewares.registration import RegistrationMiddleware
from bot.handlers.basic import setup_handlers  

bot = Bot(token=settings.BOT_TOKEN)

print("Регистрируем middleware...")
bot.labeler.message_view.register_middleware(RegistrationMiddleware)

print("Регистрируем хендлеры...")
setup_handlers(bot)

print("Бот готов")