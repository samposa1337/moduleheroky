# meta developer: @samposa_1337


from .. import loader, utils

@loader.tds
class MorseRuModule(loader.Module):
    """Русская азбука Морзе"""
    
    strings = {
        "name": "MorseRu",
        "help": "📡 <b>Русская азбука Морзе</b>\n\n"
               "<code>.morseru привет</code> - текст → морзе\n"
               "<code>.morseru_decode .--. .-. .. ...- . -</code> - морзе → текст\n"
               "<code>.morserua</code> - русский алфавит Морзе",
        "result": "📡 <b>Код Морзе (рус):</b>\n<code>{}</code>\n\n<i>Текст:</i> <code>{}</code>",
        "decode_result": "📡 <b>Расшифровка (рус):</b>\n<code>{}</code>\n\n<i>Морзе:</i> <code>{}</code>",
        "empty": "❌ <b>Введите текст!</b>",
        "invalid_morse": "❌ <b>Некорректный код Морзе!</b>",
        "alphabet": "🔤 <b>Русский алфавит Морзе</b>\n\n{}"
    }
    
    def __init__(self):
        # Русская азбука Морзе
        self.morse_dict = {
            'А': '.-', 'Б': '-...', 'В': '.--', 'Г': '--.', 'Д': '-..',
            'Е': '.', 'Ё': '.', 'Ж': '...-', 'З': '--..', 'И': '..',
            'Й': '.---', 'К': '-.-', 'Л': '.-..', 'М': '--', 'Н': '-.',
            'О': '---', 'П': '.--.', 'Р': '.-.', 'С': '...', 'Т': '-',
            'У': '..-', 'Ф': '..-.', 'Х': '....', 'Ц': '-.-.', 'Ч': '---.',
            'Ш': '----', 'Щ': '--.-', 'Ъ': '--.--', 'Ы': '-.--', 'Ь': '-..-',
            'Э': '..-..', 'Ю': '..--', 'Я': '.-.-',
            '1': '.----', '2': '..---', '3': '...--', '4': '....-',
            '5': '.....', '6': '-....', '7': '--...', '8': '---..',
            '9': '----.', '0': '-----', ' ': '/',
            '.': '.-.-.-', ',': '--..--', '?': '..--..', '!': '-.-.--',
            '-': '-....-', '(': '-.--.', ')': '-.--.-', '"': '.-..-.',
            ':': '---...', ';': '-.-.-.', '+': '.-.-.', '=': '-...-',
            '/': '-..-.', '@': '.--.-.', '$': '...-..-'
        }
        
        # Обратный словарь
        self.reverse_morse = {v: k for k, v in self.morse_dict.items()}

    @loader.command(ru_doc="Текст (рус) → Морзе")
    async def morseru(self, message):
        """Преобразовать русский текст в азбуку Морзе"""
        args = utils.get_args_raw(message)
        if not args:
            return await utils.answer(message, self.strings("help"))
        
        text = args.upper()
        morse_result = []
        
        for char in text:
            if char in self.morse_dict:
                morse_result.append(self.morse_dict[char])
            else:
                # Попробуем английскую букву как альтернативу
                eng_to_rus = {
                    'A': 'А', 'B': 'Б', 'C': 'Ц', 'D': 'Д', 'E': 'Е',
                    'F': 'Ф', 'G': 'Г', 'H': 'Х', 'I': 'И', 'J': 'Й',
                    'K': 'К', 'L': 'Л', 'M': 'М', 'N': 'Н', 'O': 'О',
                    'P': 'П', 'Q': 'Щ', 'R': 'Р', 'S': 'С', 'T': 'Т',
                    'U': 'У', 'V': 'Ж', 'W': 'В', 'X': 'Ь', 'Y': 'Ы',
                    'Z': 'З'
                }
                if char in eng_to_rus:
                    rus_char = eng_to_rus[char]
                    if rus_char in self.morse_dict:
                        morse_result.append(self.morse_dict[rus_char])
                    else:
                        morse_result.append('?')
                else:
                    morse_result.append('?')
        
        morse_text = ' '.join(morse_result)
        
        await utils.answer(
            message,
            self.strings("result").format(morse_text, args)
        )

    @loader.command(ru_doc="Морзе → Текст (рус)")
    async def morseru_decode(self, message):
        """Расшифровать русскую азбуку Морзе"""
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
                text_result.append('?')
        
        decoded_text = ''.join(text_result)
        
        await utils.answer(
            message,
            self.strings("decode_result").format(decoded_text, args)
        )

    @loader.command(ru_doc="Показать русский алфавит Морзе")
    async def morserua(self, message):
        """Русский алфавит азбуки Морзе"""
        # Русские буквы
        alphabet_text = "<b>Русские буквы:</b>\n"
        
        rus_letters = [('А', '.-'), ('Б', '-...'), ('В', '.--'), ('Г', '--.'), ('Д', '-..'),
                      ('Е', '.'), ('Ё', '.'), ('Ж', '...-'), ('З', '--..'), ('И', '..'),
                      ('Й', '.---'), ('К', '-.-'), ('Л', '.-..'), ('М', '--'), ('Н', '-.'),
                      ('О', '---'), ('П', '.--.'), ('Р', '.-.'), ('С', '...'), ('Т', '-'),
                      ('У', '..-'), ('Ф', '..-.'), ('Х', '....'), ('Ц', '-.-.'), ('Ч', '---.'),
                      ('Ш', '----'), ('Щ', '--.-'), ('Ъ', '--.--'), ('Ы', '-.--'), ('Ь', '-..-'),
                      ('Э', '..-..'), ('Ю', '..--'), ('Я', '.-.-')]
        
        for i in range(0, len(rus_letters), 4):
            line = ""
            for j in range(i, min(i+4, len(rus_letters))):
                letter, code = rus_letters[j]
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
                ('!', '-.-.--'), ('-', '-....-'), ('/', '-..-.')]
        
        for sign, code in signs:
            alphabet_text += f"<b>{sign}:</b> <code>{code}</code>  "
        
        alphabet_text += "\n\n<i>Пробел:</i> <code>/</code>\n"
        alphabet_text += "\n<i>Ё кодируется как Е</i>"
        
        await utils.answer(
            message,
            self.strings("alphabet").format(alphabet_text)
        )

    @loader.command(ru_doc="Быстрый перевод в русскую Морзе")
    async def mr(self, message):
        """Быстрый перевод .mr <текст>"""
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
