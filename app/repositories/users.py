# app/repositories/users.py
from app.database.database import Base
from app.models.user import User
from app.schemas.users import UserRead
from .base import BaseRepository

class UsersRepository(BaseRepository):
    model: Base = User
    schema: UserRead = UserRead