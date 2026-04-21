from vkbottle import Keyboard, KeyboardButtonColor, Callback

def get_main_keyboard():
    keyboard = Keyboard(inline=True)
    keyboard.add(Callback("Кнопка 1", payload={"cmd": "button_1"}), color=KeyboardButtonColor.PRIMARY)
    keyboard.row()
    keyboard.add(Callback("Кнопка 2", payload={"cmd": "button_2"}), color=KeyboardButtonColor.SECONDARY)
    return keyboard.get_json()