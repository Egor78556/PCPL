from bot import GuideBot
from telegram_api import dispatch


class TestAPI:
    def __init__(self):
        self.calls = []

    def call(self, method, **payload):
        self.calls.append((method, payload))


def exercise(bot, event, selected, expected_text, expected_buttons, user=101):
    api = TestAPI()
    message = {"chat": {"id": user, "type": "private"}, "from": {"id": user}}
    if selected:
        update = {"callback_query": {"id": "test-callback", "from": {"id": user},
                                    "message": message, "data": event}}
        expected_methods = ["answerCallbackQuery", "sendMessage"]
    else:
        update = {"message": {**message, "text": event}}
        expected_methods = ["sendMessage"]
    dispatch(update, bot, api)
    assert [method for method, _ in api.calls] == expected_methods
    reply = api.calls[-1][1]
    assert reply["chat_id"] == user
    assert reply["text"].startswith(expected_text), reply
    buttons = [button["text"] for row in reply["reply_markup"]["inline_keyboard"]
               for button in row]
    assert buttons == expected_buttons, buttons
    print(f"Пользователь {user} → {event}")
    print(f"Бот → {reply['text']}")
    print(f"Кнопки: {', '.join(buttons)}")
    if selected:
        print("Нажатие подтверждено")
    print()

if __name__ == "__main__":
    bot = GuideBot()
    main_menu = ["Python", "F#", "О боте"]
    exercise(bot, "/start", False, "ПиКЯП.", main_menu)
    exercise(bot, "python", True, "Python.", ["К меню"])
    exercise(bot, "menu", True, "ПиКЯП.", main_menu)
    exercise(bot, "fsharp", True, "F#.", ["К меню"])
    exercise(bot, "about", True, "Этот бот", ["К меню"])
    exercise(bot, "неизвестно", False, "Выбери раздел", main_menu)
    print("Все 6 проверок пройдены.")
