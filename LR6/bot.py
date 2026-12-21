"""Викторина на основе конечного автомата из трёх состояний."""
from dataclasses import dataclass
from enum import Enum, auto

from telegram_api import keyboard, serve


class State(Enum):
    TOPIC = auto()
    ANSWER = auto()
    RESULT = auto()


@dataclass
class Session:
    state: State = State.TOPIC
    topic: str = ""


QUESTIONS = {
    "python": ("Python: какое ключевое слово выдаёт значение генератора?",
               ("yield", "return"), 0),
    "fsharp": ("F#: какой оператор передаёт значение в функцию?",
               (">>", "|>"), 1),
}
TOPICS = keyboard((("Python", "topic:python"), ("F#", "topic:fsharp")))
AGAIN = keyboard((("Сыграть ещё", "again"),))


class QuizBot:
    def __init__(self):
        self.sessions = {}

    def respond(self, user, event):
        session = self.sessions.setdefault(user, Session())
        if event in ("/start", "/cancel"):
            self.sessions[user] = Session()
            return "Выбери тему викторины.", TOPICS

        if session.state is State.TOPIC:
            topic = event.removeprefix("topic:")
            if event.startswith("topic:") and topic in QUESTIONS:
                session.topic = topic
                session.state = State.ANSWER
                return self.question(session)
            return "Выбери тему с помощью кнопок.", TOPICS

        if session.state is State.ANSWER:
            prefix = f"answer:{session.topic}:"
            if event in (prefix + "0", prefix + "1"):
                _, options, correct = QUESTIONS[session.topic]
                chosen = int(event[-1])
                session.state = State.RESULT
                if chosen == correct:
                    return f"Верно! Ответ: {options[correct]}.", AGAIN
                return f"Неверно. Правильный ответ: {options[correct]}.", AGAIN
            return self.question(session)

        if event == "again":
            self.sessions[user] = Session()
            return "Выбери тему викторины.", TOPICS
        return "Раунд завершён. Нажми «Сыграть ещё».", AGAIN

    def question(self, session):
        text, options, _ = QUESTIONS[session.topic]
        row = tuple((option, f"answer:{session.topic}:{index}")
                    for index, option in enumerate(options))
        return text, keyboard(row)


if __name__ == "__main__":
    serve(QuizBot())
