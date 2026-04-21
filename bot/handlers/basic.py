
from vkbottle.bot import Bot, Message
from vkbottle import Keyboard, Callback, GroupTypes, GroupEventType
from bot.keyboards import get_main_keyboard

def setup_handlers(bot: Bot):

    @bot.on.message(text="привет")
    async def hello_handler(message: Message, user):
        await message.answer(f"Привет, {user.first_name}!")

    @bot.on.message(text="меню")
    async def menu_handler(message: Message):
        await message.answer("Выберите действие:", keyboard=get_main_keyboard())

    # Единый обработчик для всех callback-кнопок
    @bot.on.raw_event(GroupEventType.MESSAGE_EVENT, dataclass=GroupTypes.MessageEvent)
    async def handle_callback(event: GroupTypes.MessageEvent):
        payload = event.object.payload
        cmd = payload.get("cmd")

        # Отвечаем на callback, чтобы кнопка перестала "грузиться"
        await bot.api.messages.send_message_event_answer(
            event_id=event.object.event_id,
            user_id=event.object.user_id,
            peer_id=event.object.peer_id,
            event_data='{"type": "show_snackbar", "text": "Команда принята!"}'
        )

        if cmd == "button_1":
            await bot.api.messages.send(
                peer_id=event.object.peer_id,
                message="Вы нажали первую кнопку!",
                random_id=0
            )
        elif cmd == "button_2":
            await bot.api.messages.send(
                peer_id=event.object.peer_id,
                message="Вы нажали вторую кнопку!",
                random_id=0
            )