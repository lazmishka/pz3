class BaseCipher:
    """
    Базовый класс-дескриптор для шифровальных систем.
    Обеспечивает хранение текстовых данных в защищенном атрибуте.
    """

    def __init__(self):
        self.name = None

    def __set_name__(self, owner, name):
        """
        Автоматически вызывается при создании дескриптора в классе-владельце.

        :param owner: Класс-владелец дескриптора
        :param name: Имя, под которым дескриптор определен в классе-владельце
        """
        self.name = f"_{name}"

    def __get__(self, obj, objtype=None):
        """
        Возвращает значение атрибута из экземпляра класса-владельца.

        :param obj: Экземпляр класса-владельца или None (при доступе через класс)
        :param objtype: Класс-владелец
        :return: Значение атрибута или пустая строка, если атрибут не существует
        """
        if obj is None:
            return self
        return getattr(obj, self.name, "")

    def __set__(self, obj, value):
        """
        Устанавливает значение атрибута в экземпляре класса-владельца.

        :param obj: Экземпляр класса-владельца
        :param value: Устанавливаемое значение (должно быть строкой)
        :raises TypeError: Если передано не строковое значение
        """
        if isinstance(value, str):
            setattr(obj, self.name, value)
        else:
            raise TypeError("Value must be a string")


class CaesarCipher(BaseCipher):
    """
    Дескриптор для шифрования и дешифрования методом Цезаря.

    Алгоритм шифра Цезаря заменяет каждую букву алфавита на букву,
    находящуюся на фиксированной позиции дальше в алфавите.
    """

    def __init__(self, shift=3):
        """
        Инициализирует дескриптор шифра Цезаря с указанным сдвигом.

        :param shift: Величина сдвига для шифрования (по умолчанию 3)
        """
        super().__init__()
        self.shift = shift

    def encrypt(self, text, shift=None):
        """
        Шифрует текст методом Цезаря с заданным сдвигом.

        :param text: Исходный текст для шифрования
        :param shift: Величина сдвига (если None, используется self.shift)
        :return: Зашифрованный текст
        :raises TypeError: Если текст не является строкой
        """
        if shift is None:
            shift = self.shift

        if not isinstance(text, str):
            raise TypeError("Text must be a string")

        result = []
        for char in text:
            if char.isalpha():
                # Определяем базовый код для верхнего или нижнего регистра
                base = ord('A') if char.isupper() else ord('a')
                # Применяем сдвиг по модулю 26 (размер английского алфавита)
                shifted = (ord(char) - base + shift) % 26
                result.append(chr(base + shifted))
            else:
                # Неалфавитные символы остаются без изменений
                result.append(char)
        return ''.join(result)

    def decrypt(self, text, shift=None):
        """
        Дешифрует текст, зашифрованный методом Цезаря.

        :param text: Зашифрованный текст
        :param shift: Величина сдвига, использованная при шифровании
                     (если None, используется self.shift)
        :return: Расшифрованный текст
        """
        if shift is None:
            shift = self.shift
        # Дешифрование - это шифрование с обратным сдвигом
        return self.encrypt(text, -shift)


class AtbashCipher(BaseCipher):
    """
    Дескриптор для шифрования и дешифрования методом Атбаш.

    Алгоритм Атбаш заменяет каждую букву алфавита на симметричную ей
    относительно центра алфавита (A ↔ Z, B ↔ Y и т.д.).
    """

    def __init__(self):
        """Инициализирует дескриптор шифра Атбаш."""
        super().__init__()

    def encrypt(self, text):
        """
        Шифрует текст методом Атбаш.

        :param text: Исходный текст для шифрования
        :return: Зашифрованный текст
        :raises TypeError: Если текст не является строкой
        """
        if not isinstance(text, str):
            raise TypeError("Text must be a string")

        result = []
        for char in text:
            if char.isalpha():
                if char.isupper():
                    # Для заглавных букв: A(65) ↔ Z(90)
                    result.append(chr(ord('Z') - (ord(char) - ord('A'))))
                else:
                    # Для строчных букв: a(97) ↔ z(122)
                    result.append(chr(ord('z') - (ord(char) - ord('a'))))
            else:
                # Неалфавитные символы остаются без изменений
                result.append(char)
        return ''.join(result)

    def decrypt(self, text):
        """
        Дешифрует текст, зашифрованный методом Атбаш.

        :param text: Зашифрованный текст
        :return: Расшифрованный текст
        """
        # Алгоритм Атбаш симметричен: шифрование = дешифрование
        return self.encrypt(text)


def caesar_encrypt(text, shift=3):
    """
    Вспомогательная функция для быстрого шифрования методом Цезаря.

    :param text: Исходный текст для шифрования
    :param shift: Величина сдвига (по умолчанию 3)
    :return: Зашифрованный текст
    """
    cipher = CaesarCipher(shift)
    return cipher.encrypt(text, shift)


def caesar_decrypt(text, shift=3):
    """
    Вспомогательная функция для быстрого дешифрования методом Цезаря.

    :param text: Зашифрованный текст
    :param shift: Величина сдвига, использованная при шифровании (по умолчанию 3)
    :return: Расшифрованный текст
    """
    cipher = CaesarCipher(shift)
    return cipher.decrypt(text, shift)


def atbash_encrypt(text):
    """
    Вспомогательная функция для быстрого шифрования методом Атбаш.

    :param text: Исходный текст для шифрования
    :return: Зашифрованный текст
    """
    cipher = AtbashCipher()
    return cipher.encrypt(text)


def atbash_decrypt(text):
    """
    Вспомогательная функция для быстрого дешифрования методом Атбаш.

    :param text: Зашифрованный текст
    :return: Расшифрованный текст
    """
    cipher = AtbashCipher()
    return cipher.decrypt(text)


if __name__ == "__main__":
    print("Тест шифра Цезаря:")
    original = "Text for encryption"
    encrypted = caesar_encrypt(original, shift=3)
    decrypted = caesar_decrypt(encrypted, shift=3)
    print(f"Исходный текст: {original}")
    print(f"Зашифрованный текст: {encrypted}")
    print(f"Расшифрованный текст: {decrypted}")

    print("\nТест шифра Атбаш:")
    original2 = "Text for encryption"
    encrypted2 = atbash_encrypt(original2)
    decrypted2 = atbash_decrypt(encrypted2)
    print(f"Исходный текст: {original2}")
    print(f"Зашифрованный текст: {encrypted2}")
    print(f"Расшифрованный текст: {decrypted2}")