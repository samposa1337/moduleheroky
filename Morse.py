# meta developer: @samposa_1337

from .. import loader, utils

@loader.tds
class MorseModule(loader.Module):
    """Преобразование текста в азбуку Морзе"""
    
    strings = {
        "name": "Morse",
        "help": "📡 <b>Азбука Морзе</b>\n\n"
               "<code>.morse привет</code> - текст → морзе\n"
               "<code>.morse_decode .... ..</code> - морзе → текст\n"
               "<code>.morsea</code> - алфавит Морзе",
        "result": "📡 <b>Код Морзе:</b>\n<code>{}</code>\n\n<i>Текст:</i> <code>{}</code>",
        "decode_result": "📡 <b>Расшифровка:</b>\n<code>{}</code>\n\n<i>Морзе:</i> <code>{}</code>",
        "empty": "❌ <b>Введите текст!</b>",
        "invalid_morse": "❌ <b>Некорректный код Морзе!</b>\nИспользуйте только точки и тире.",
        "alphabet": "🔤 <b>Алфавит Морзе</b>\n\n{}"
    }
    
    def __init__(self):
        # Словарь Морзе
        self.morse_dict = {
            'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
            'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
            'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
            'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
            'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
            'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
            '4': '....-', '5': '.....', '6': '-....', '7': '--...',
            '8': '---..', '9': '----.', '0': '-----', ' ': '/',
            '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.',
            '!': '-.-.--', '/': '-..-.', '(': '-.--.', ')': '-.--.-',
            '&': '.-...', ':': '---...', ';': '-.-.-.', '=': '-...-',
            '+': '.-.-.', '-': '-....-', '_': '..--.-', '"': '.-..-.',
            '$': '...-..-', '@': '.--.-.'
        }
        
        # Обратный словарь
        self.reverse_morse = {v: k for k, v in self.morse_dict.items()}

    @loader.command(ru_doc="Текст → Морзе")
    async def morse(self, message):
        """Преобразовать текст в азбуку Морзе"""
        args = utils.get_args_raw(message)
        if not args:
            return await utils.answer(message, self.strings("help"))
        
        text = args.upper()
        morse_result = []
        
        for char in text:
            if char in self.morse_dict:
                morse_result.append(self.morse_dict[char])
            else:
                morse_result.append('?')  # Для неизвестных символов
        
        morse_text = ' '.join(morse_result)
        
        await utils.answer(
            message,
            self.strings("result").format(morse_text, args)
        )

    @loader.command(ru_doc="Морзе → Текст")
    async def morse_decode(self, message):
        """Расшифровать азбуку Морзе"""
        args = utils.get_args_raw(message)
        if not args:
            return await utils.answer(message, self.strings("empty"))
        
        morse_parts = args.split(' ')
        text_result = []
        
        for code in morse_parts:
            if code in self.reverse_morse:
                text_result.append(self.reverse_morse[code])
            elif code == '':
                text_result.append(' ')
            else:
                text_result.append('?')  # Для неизвестных кодов
        
        decoded_text = ''.join(text_result)
        
        await utils.answer(
            message,
            self.strings("decode_result").format(decoded_text, args)
        )

    @loader.command(ru_doc="Показать алфавит Морзе")
    async def morsea(self, message):
        """Алфавит азбуки Морзе"""
        alphabet_text = ""
        
        # Группируем по 5 букв в строку для удобства
        letters = list(self.morse_dict.items())[:26]  # Только буквы A-Z
        
        for i in range(0, len(letters), 5):
            line = ""
            for j in range(i, min(i+5, len(letters))):
                letter, code = letters[j]
                line += f"<b>{letter}:</b> <code>{code}</code>  "
            alphabet_text += line.strip() + "\n"
        
        # Цифры
        alphabet_text += "\n<b>Цифры:</b>\n"
        for num in range(10):
            code = self.morse_dict[str(num)]
            alphabet_text += f"<b>{num}:</b> <code>{code}</code>  "
        
        # Знаки препинания
        alphabet_text += "\n\n<b>Знаки препинания:</b>\n"
        signs = [('.', '.-.-.-'), (',', '--..--'), ('?', '..--..'), 
                ('!', '-.-.--'), ('/', '-..-.'), ('@', '.--.-.')]
        
        for sign, code in signs:
            alphabet_text += f"<b>{sign}:</b> <code>{code}</code>  "
        
        alphabet_text += "\n\n<i>Пробел:</i> <code>/</code>"
        
        await utils.answer(
            message,
            self.strings("alphabet").format(alphabet_text)
        )

    @loader.command(ru_doc="Быстрый перевод в Морзе")
    async def m(self, message):
        """Быстрый перевод .m <текст>"""
        args = utils.get_args_raw(message)
        if not args:
            return
        
        text = args.upper()
        morse_result = []
        
        for char in text:
            if char in self.morse_dict:
                morse_result.append(self.morse_dict[char])
        
        morse_text = ' '.join(morse_result)
        
        if morse_text:
            await utils.answer(message, f"<code>{morse_text}</code>")
