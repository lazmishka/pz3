from caesar_atbash_ciph import CaesarCipher, AtbashCipher


class CipherMessage:
    """
    Класс для работы с сообщениями через дескрипторы шифров.
    Использует шифр Цезаря (со сдвигом 3 по умолчанию) и шифр Атбаш.
    """
    caesar_message = CaesarCipher(shift=3)
    atbash_message = AtbashCipher()

    def __init__(self, text=""):
        """
        Инициализирует объект с исходным текстом.
        Текст сохраняется в оба дескриптора (для Caesar и Atbash).

        :param text: Исходный текст сообщения (по умолчанию пустая строка)
        """
        self.caesar_message = text
        self.atbash_message = text

    def encrypt_caesar(self, shift=None):
        """
        Шифрует текущее сообщение шифром Цезаря.

        :param shift: Величина сдвига для шифрования.
                     Если не указан, используется значение по умолчанию из дескриптора.
        :return: Зашифрованный текст
        """
        caesar_descriptor = type(self).caesar_message
        current_text = self.caesar_message
        return caesar_descriptor.encrypt(current_text, shift)

    def decrypt_caesar(self, shift=None):
        """
        Дешифрует текущее сообщение, зашифрованное шифром Цезаря.

        :param shift: Величина сдвига для дешифрования.
                     Если не указан, используется значение по умолчанию из дескриптора.
        :return: Расшифрованный текст
        """
        caesar_descriptor = type(self).caesar_message
        current_text = self.caesar_message
        return caesar_descriptor.decrypt(current_text, shift)

    def encrypt_atbash(self):
        """
        Шифрует текущее сообщение шифром Атбаш.

        :return: Зашифрованный текст
        """
        atbash_descriptor = type(self).atbash_message
        current_text = self.atbash_message
        return atbash_descriptor.encrypt(current_text)

    def decrypt_atbash(self):
        """
        Дешифрует текущее сообщение, зашифрованное шифром Атбаш.

        :return: Расшифрованный текст
        """
        atbash_descriptor = type(self).atbash_message
        current_text = self.atbash_message
        return atbash_descriptor.decrypt(current_text)