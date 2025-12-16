# meta developer: @samposa_1337

import pytz
import datetime
from .. import loader, utils

@loader.tds
class HerokuTimeModule(loader.Module):
    """Показывает время и дату для Heroku с поддержкой разных часовых поясов"""
    
    strings = {
        "name": "HerokuTime",
        "time": "🕐 <b>Текущее время:</b> <code>{}</code>\n📅 <b>Дата:</b> <code>{}</code>\n🌍 <b>Часовой пояс:</b> <code>{}</code>\n⚡ <b>Heroku Server Time</b>",
        "time_format": "%H:%M:%S",
        "date_format": "%d.%m.%Y",
        "tz_set": "✅ Часовой пояс установлен на: <code>{}</code>",
        "tz_invalid": "❌ Неверный часовой пояс. Пример: Europe/Moscow, Asia/Vladivostok, UTC",
        "tz_current": "🌍 Текущий часовой пояс: <code>{}</code>",
        "available_tz": "📋 <b>Доступные часовые пояса:</b>\n<code>{}</code>",
        "date_custom": "📅 <b>Дата в формате {format}:</b> <code>{date}</code>",
    }

    def __init__(self):
        self.config = loader.ModuleConfig(
            loader.ConfigValue(
                "timezone",
                "UTC",
                "Часовой пояс по умолчанию",
                validator=loader.validators.String()
            ),
            loader.ConfigValue(
                "time_format",
                "%H:%M:%S",
                "Формат времени (strftime)",
                validator=loader.validators.String()
            ),
            loader.ConfigValue(
                "date_format",
                "%d.%m.%Y",
                "Формат даты (strftime)",
                validator=loader.validators.String()
            ),
        )

    async def client_ready(self, client, db):
        self.client = client
        self.db = db
        # Проверяем сохраненный часовой пояс
        saved_tz = self.db.get("HerokuTime", "timezone", self.config["timezone"])
        try:
            pytz.timezone(saved_tz)  # Проверка валидности
        except:
            saved_tz = "UTC"
            self.db.set("HerokuTime", "timezone", saved_tz)

    @loader.command(ru_doc="Показать текущее время и дату на сервере Heroku")
    async def herokutimecmd(self, message):
        """Показать время и дату на Heroku"""
        tz_name = self.db.get("HerokuTime", "timezone", self.config["timezone"])
        
        try:
            tz = pytz.timezone(tz_name)
        except:
            tz = pytz.timezone("UTC")
            self.db.set("HerokuTime", "timezone", "UTC")
            tz_name = "UTC"
        
        now = datetime.datetime.now(tz)
        
        time_format = self.db.get("HerokuTime", "time_format", self.config["time_format"])
        date_format = self.db.get("HerokuTime", "date_format", self.config["date_format"])
        
        time_str = now.strftime(time_format)
        date_str = now.strftime(date_format)
        
        await utils.answer(
            message,
            self.strings("time").format(time_str, date_str, tz_name)
        )

    @loader.command(ru_doc="Установить часовой пояс (например: Europe/Moscow)")
    async英雄 settzcmd(self, message):
        """Установить часовой пояс"""
        args = utils.get_args_raw(message)
        if not args:
            return await utils.answer(message, self.strings("tz_invalid"))
        
        try:
            tz = pytz.timezone(args)
            self.db.set("HerokuTime", "timezone", args)
            await utils.answer(
                message,
                self.strings("tz_set").format(args)
            )
        except:
            await utils.answer(message, self.strings("tz_invalid"))

    @loader.command(ru_doc="Показать текущий часовой пояс")
    async英雄 tzcmd(self, message):
        """Показать текущий часовой пояс"""
        tz_name = self.db.get("HerokuTime", "timezone", self.config["timezone"])
        await utils.answer(
            message,
            self.strings("tz_current").format(tz_name)
        )

    @loader.command(ru_doc="Показать доступные часовые пояса")
    async英雄 tzlistcmd(self, message):
        """Показать список часовых поясов"""
        common_tz = [
            "UTC",
            "Europe/Moscow",
            "Europe/London",
            "Europe/Berlin",
            "America/New_York",
            "America/Los_Angeles",
            "Asia/Tokyo",
            "Asia/Shanghai",
            "Asia/Dubai",
            "Australia/Sydney",
            "Asia/Almaty",
            "Asia/Yekaterinburg",
            "Asia/Krasnoyarsk",
            "Asia/Irkutsk",
            "Asia/Vladivostok",
        ]
        
        tz_list = "\n".join(common_tz)
        await utils.answer(
            message,
            self.strings("available_tz").format(tz_list)
        )

    @loader.command(ru_doc="Показать дату в разных форматах")
    async英雄 datecmd(self, message):
        """Показать дату в разных форматах"""
        tz_name = self.db.get("HerokuTime", "timezone", self.config["timezone"])
        
        try:
            tz = pytz.timezone(tz_name)
        except:
            tz = pytz.timezone("UTC")
        
        now = datetime.datetime.now(tz)
        
        formats = [
            ("%d.%m.%Y", "DD.MM.YYYY"),
            ("%Y-%m-%d", "YYYY-MM-DD"),
            ("%m/%d/%Y", "MM/DD/YYYY"),
            ("%d %B %Y", "DD Month YYYY (RU)"),
            ("%A, %d %B %Y", "Weekday, DD Month YYYY"),
        ]
        
        result = "📅 <b>Дата в разных форматах:</b>\n\n"
        for fmt, desc in formats:
            date_str = now.strftime(fmt)
            result += f"• <b>{desc}:</b> <code>{date_str}</code>\n"
        
        result += f"\n🌍 <i>Часовой пояс: {tz_name}</i>"
        await utils.answer(message, result)

    @loader.command(ru_doc="Показать UNIX timestamp")
    async英雄 timestampcmd(self, message):
        """Показать UNIX timestamp"""
        import time
        timestamp = int(time.time())
        await utils.answer(
            message,
            f"⏱️ <b>UNIX Timestamp:</b> <code>{timestamp}</code>\n"
            f"📅 <b>Время:</b> <code>{datetime.datetime.utcfromtimestamp(timestamp)}</code> UTC\n\n"
            f"<i>Используйте .timestamp [число] для конвертации</i>"
        )

    @loader.command(ru_doc="Конвертировать UNIX timestamp в дату")
    async英雄 tsconvertcmd(self, message):
        """Конвертировать timestamp в дату"""
        args = utils.get_args_raw(message)
        if not args:
            return await utils.answer(
                message,
                "❌ Укажите timestamp. Пример: <code>.ts 1672531199</code>"
            )
        
        try:
            timestamp = int(args)
            tz_name = self.db.get("HerokuTime", "timezone", self.config["timezone"])
            tz = pytz.timezone(tz_name)
            
            dt_utc = datetime.datetime.utcfromtimestamp(timestamp)
            dt_local = dt_utc.replace(tzinfo=pytz.utc).astimezone(tz)
            
            time_format = self.db.get("HerokuTime", "time_format", self.config["time_format"])
            date_format = self.db.get("HerokuTime", "date_format", self.config["date_format"])
            
            await utils.answer(
                message,
                f"⏱️ <b>Timestamp:</b> <code>{timestamp}</code>\n"
                f"🌍 <b>Локальное время ({tz_name}):</b>\n"
                f"• <b>Дата:</b> <code>{dt_local.strftime(date_format)}</code>\n"
                f"• <b>Время:</b> <code>{dt_local.strftime(time_format)}</code>\n"
                f"🌐 <b>UTC время:</b> <code>{dt_utc}</code>"
            )
        except ValueError:
            await utils.answer(message, "❌ Неверный timestamp. Используйте целое число.")

    @loader.command(ru_doc="Показать информацию о временной зоне сервера")
    async def serverinfocmd(self, message):
        """Информация о времени на сервере"""
        import time
        import os
        
        # Время сервера
        server_time = time.time()
        utc_now = datetime.datetime.utcnow()
        
        # Информация о Heroku (если доступно)
        heroku_info = ""
        if os.environ.get('DYNO'):
            heroku_info = (
                f"🏗️ <b>Heroku Dyno:</b> <code>{os.environ.get('DYNO', 'N/A')}</code>\n"
                f"📊 <b>Heroku App:</b> <code>{os.environ.get('HEROKU_APP_NAME', 'N/A')}</code>\n"
            )
        
        # Текущий часовой пояс
        tz_name = self.db.get("HerokuTime", "timezone", self.config["timezone"])
        
        await utils.answer(
            message,
            f"⚡ <b>Информация о времени сервера</b>\n\n"
            f"⏰ <b>Серверное время (UTC):</b> <code>{utc_now}</code>\n"
            f"⏱️ <b>UNIX Timestamp:</b> <code>{int(server_time)}</code>\n"
            f"🌍 <b>Установленный часовой пояс:</b> <code>{tz_name}</code>\n"
            f"{heroku_info}\n"
            f"<i>Используйте .herokutime для текущего времени</i>"
        )
