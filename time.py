# meta developer: @samposa_1337
# scope: heroku_only

import pytz
import datetime
from .. import loader, utils

@loader.tds
class HerokuTimeModule(loader.Module):
    """Показывает время и дату для Heroku"""
    
    strings = {
        "name": "HerokuTime",
        "time": "🕐 <b>Текущее время на Heroku:</b>\n<code>{}</code>\n📅 <b>Дата:</b> <code>{}</code>\n🌍 <b>Часовой пояс:</b> <code>{}</code>",
    }

    def __init__(self):
        self.config = loader.ModuleConfig(
            loader.ConfigValue(
                "timezone",
                "UTC",
                "Часовой пояс",
                validator=loader.validators.String()
            ),
        )

    async def client_ready(self, client, db):
        self.client = client
        self.db = db

    @loader.command(ru_doc="Показать текущее время и дату на Heroku")
    async def timecmd(self, message):
        """Показать время и дату"""
        tz_name = self.db.get("HerokuTime", "timezone", self.config["timezone"])
        
        try:
            tz = pytz.timezone(tz_name)
        except:
            tz = pytz.timezone("UTC")
            tz_name = "UTC"
        
        now = datetime.datetime.now(tz)
        
        # Форматирование времени и даты
        time_str = now.strftime("%H:%M:%S")
        date_str = now.strftime("%d.%m.%Y")
        
        await utils.answer(
            message,
            self.strings("time").format(time_str, date_str, tz_name)
        )

    @loader.command(ru_doc="Установить часовой пояс")
    async def tzcmd(self, message):
        """Установить часовой пояс"""
        args = utils.get_args_raw(message)
        if not args:
            # Если аргументов нет, показываем текущий часовой пояс
            tz_name = self.db.get("HerokuTime", "timezone", self.config["timezone"])
            return await utils.answer(
                message,
                f"🌍 Текущий часовой пояс: <code>{tz_name}</code>\n"
                f"Используйте: <code>.tz Europe/Moscow</code>"
            )
        
        try:
            # Проверяем валидность часового пояса
            pytz.timezone(args)
            self.db.set("HerokuTime", "timezone", args)
            await utils.answer(
                message,
                f"✅ Часовой пояс установлен на: <code>{args}</code>"
            )
        except:
            await utils.answer(
                message,
                "❌ Неверный часовой пояс.\n"
                "Примеры: Europe/Moscow, UTC, Asia/Almaty"
            )
