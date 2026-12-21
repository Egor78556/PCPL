from bot import QuizBot, State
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
    bot = QuizBot()
    topics = ["Python", "F#"]
    exercise(bot, "/start", False, "Выбери тему", topics)
    assert bot.sessions[(101, 101)].state is State.TOPIC
    exercise(bot, "topic:python", True, "Python:", ["yield", "return"])
    assert bot.sessions[(101, 101)].state is State.ANSWER
    exercise(bot, "answer:fsharp:1", True, "Python:", ["yield", "return"])
    exercise(bot, "answer:python:0", True, "Верно!", ["Сыграть ещё"])
    assert bot.sessions[(101, 101)].state is State.RESULT
    exercise(bot, "/start", False, "Выбери тему", topics, user=202)
    assert bot.sessions[(101, 101)].state is State.RESULT
    exercise(bot, "again", True, "Выбери тему", topics)
    exercise(bot, "topic:fsharp", True, "F#:", [">>", "|>"])
    exercise(bot, "answer:fsharp:0", True, "Неверно.", ["Сыграть ещё"])
    exercise(bot, "/cancel", False, "Выбери тему", topics)
    assert bot.sessions[(101, 101)].state is State.TOPIC
    print("Все 9 проверок пройдены.")
