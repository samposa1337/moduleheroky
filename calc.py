# meta developer: @samposa_1337
# scope: heroku_only

from .. import loader, utils

@loader.tds
class CalcModule(loader.Module):
    """Простой калькулятор"""
    
    strings = {
        "name": "Calc",
        "result": "🧮 <b>Результат:</b> <code>{}</code>\n<code>{} = {}</code>",
        "error": "❌ <b>Ошибка вычисления!</b>\nПроверьте выражение.",
        "help": "📋 <b>Калькулятор</b>\n\n"
               "<code>.calc 2+2</code> - сложение\n"
               "<code>.calc 10-5</code> - вычитание\n"
               "<code>.calc 5*5</code> - умножение\n"
               "<code>.calc 10/2</code> - деление\n"
               "<code>.calc 2**3</code> - степень\n"
               "<code>.calc 10%3</code> - остаток\n\n"
               "Можно использовать скобки: <code>.calc (2+3)*4</code>"
    }

    @loader.command(ru_doc="Вычислить математическое выражение")
    async def calccmd(self, message):
        """Калькулятор .calc <выражение>"""
        args = utils.get_args_raw(message)
        if not args:
            return await utils.answer(message, self.strings("help"))
        
        # Безопасное вычисление
        try:
            # Заменяем опасные символы
            expr = args.replace("×", "*").replace("÷", "/").replace("^", "**")
            
            # Проверяем на безопасные символы
            allowed_chars = "0123456789+-*/.()% "
            if "**" in expr:
                allowed_chars += "*"
            
            for char in expr:
                if char not in allowed_chars:
                    return await utils.answer(message, self.strings("error"))
            
            # Вычисляем
            result = eval(expr, {"__builtins__": {}}, {})
            
            await utils.answer(
                message,
                self.strings("result").format(result, args, result)
            )
            
        except:
            await utils.answer(message, self.strings("error"))

    @loader.command(ru_doc="Быстрое вычисление (без текста)")
    async def ccmd(self, message):
        """Быстрый калькулятор .c <выражение>"""
        args = utils.get_args_raw(message)
        if not args:
            return
        
        try:
            expr = args.replace("×", "*").replace("÷", "/").replace("^", "**")
            allowed_chars = "0123456789+-*/.()% "
            if "**" in expr:
                allowed_chars += "*"
            
            for char in expr:
                if char not in allowed_chars:
                    return
            
            result = eval(expr, {"__builtins__": {}}, {})
            
            await utils.answer(
                message,
                f"<code>{args} = {result}</code>"
            )
            
        except:
            await utils.answer(message, "❌")
