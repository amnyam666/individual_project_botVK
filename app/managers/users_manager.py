# app/managers/user_manager.py
from typing import Optional
from app.repositories.users import UsersRepository
from app.schemas.users import UserCreate, UserRead # Эти схемы мы создадим позже

class UserManager:
    """Менеджер для управления пользователями."""
    def __init__(self, users_repo: UsersRepository):
        self.users_repo = users_repo

    async def get_or_create_user(self, vk_user_id: int, first_name: str, last_name: str) -> UserRead:
        """
        Получает пользователя из БД или создаёт нового, если его нет.
        Это ключевая логика для вашего требования.
        """
        # Пытаемся найти пользователя
        user = await self.users_repo.get_one_or_none(vk_id=vk_user_id)

        if not user:
            # Если не нашли, создаём нового
            user_data = UserCreate(
                vk_id=vk_user_id,
                first_name=first_name,
                last_name=last_name,
                # Можно добавить и другие поля, например, username, если нужно
            )
            created_user = await self.users_repo.add(user_data)
            
            print(f"Создан новый пользователь: {created_user.first_name} (ID: {created_user.vk_id})")
            return created_user

        print(f"Пользователь найден: {user.first_name} (ID: {user.vk_id})")
        return user