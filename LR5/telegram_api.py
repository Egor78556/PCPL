"""Минимальный клиент Telegram Bot API для запуска учебного бота."""
from getpass import getpass
import json
import os
import re
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def keyboard(*rows):
    return {"inline_keyboard": [
        [{"text": label, "callback_data": value} for label, value in row]
        for row in rows
    ]}


class TelegramAPI:
    def __init__(self, token):
        if not re.fullmatch(r"[0-9]+:[A-Za-z0-9_-]+", token):
            raise ValueError("Неверный формат токена Telegram.")
        self.base_url = f"https://api.telegram.org/bot{token}/"

    def call(self, method, **payload):
        request = Request(self.base_url + method,
                          data=json.dumps(payload).encode("utf-8"),
                          headers={"Content-Type": "application/json"})
        try:
            with urlopen(request, timeout=40) as response:
                data = json.load(response)
        except HTTPError as exc:
            with exc:
                description = json.load(exc).get("description", "ошибка HTTP")
            raise RuntimeError(f"{method}: {description}") from None
        except (URLError, TimeoutError):
            raise RuntimeError(f"{method}: Telegram API недоступен.") from None
        if not data["ok"]:
            raise RuntimeError(f"{method}: {data.get('description', 'ошибка API')}")
        return data["result"]


def dispatch(update, bot, api):
    if "callback_query" in update:
        callback = update["callback_query"]
        api.call("answerCallbackQuery", callback_query_id=callback["id"])
        message = callback.get("message")
        if not message or "data" not in callback:
            return
        chat = message["chat"]
        sender = callback["from"]
        event = callback["data"]
    else:
        message = update.get("message", {})
        if "text" not in message or "from" not in message:
            return
        chat = message["chat"]
        sender = message["from"]
        event = message["text"]

    if chat["type"] != "private":
        return
    text, markup = bot.respond((chat["id"], sender["id"]), event)
    payload = {"chat_id": chat["id"], "text": text}
    if markup:
        payload["reply_markup"] = markup
    api.call("sendMessage", **payload)


def serve(bot):
    try:
        token = os.environ.get("TELEGRAM_BOT_TOKEN") or getpass("Токен бота: ")
        api = TelegramAPI(token.strip())
        profile = api.call("getMe")
        print(f"Бот @{profile['username']} запущен. Для выхода нажмите Ctrl+C.")
        offset = 0
        while True:
            updates = api.call("getUpdates", offset=offset, timeout=25,
                               allowed_updates=["message", "callback_query"])
            for update in updates:
                dispatch(update, bot, api)
                offset = update["update_id"] + 1
    except KeyboardInterrupt:
        print("\nБот остановлен.")
    except (ValueError, RuntimeError) as error:
        raise SystemExit(str(error)) from None
