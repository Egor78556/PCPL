"""Справочник по курсу с кнопками Telegram."""
from telegram_api import keyboard, serve


MENU = keyboard(
    (("Python", "python"), ("F#", "fsharp")),
    (("О боте", "about"),),
)
BACK = keyboard((("К меню", "menu"),))
SECTIONS = {
    "python": "Python. Генератор выдаёт значения по одному, сохраняя состояние между вызовами.",
    "fsharp": "F#. Оператор |> передаёт значение в функцию, а >> соединяет две функции.",
    "about": "Этот бот показывает карточки по курсу ПиКЯП. Выбери раздел в меню.",
}


class GuideBot:
    def respond(self, _user, event):
        if event in ("/start", "menu"):
            return "ПиКЯП. Выбери раздел.", MENU
        if event in SECTIONS:
            return SECTIONS[event], BACK
        return "Выбери раздел с помощью кнопок ниже.", MENU


if __name__ == "__main__":
    serve(GuideBot())
