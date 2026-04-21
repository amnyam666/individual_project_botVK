from pydantic import BaseModel

class UserBase(BaseModel):
    vk_id: int
    first_name: str
    last_name: str

class UserCreate(UserBase):
    """Схема для создания нового пользователя. Пока полностью повторяет UserBase."""
    pass

class UserRead(UserBase):
    """Схема для чтения данных пользователя из БД. Будет содержать ID из БД."""
    id: int

    class Config:
        from_attributes = True # Включаем поддержку ORM-режима