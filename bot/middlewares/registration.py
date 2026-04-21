from vkbottle import BaseMiddleware
from vkbottle.bot import Message
from app.database.db_manager import DBManager
from app.database.database import async_session_maker

class RegistrationMiddleware(BaseMiddleware[Message]):
    async def pre(self):
        vk_id = self.event.from_id

        user_info = await self.event.get_user()

        first_name = user_info.first_name
        last_name = user_info.last_name

        async with DBManager(async_session_maker) as db:
            user = await db.user_manager.get_or_create_user(vk_id, first_name, last_name)
            await db.commit()

        # Передаём user в хендлеры
        self.send({"user": user})