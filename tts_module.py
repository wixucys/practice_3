"""
Модуль 1: Синтез речи (Text-to-Speech)
Превращает текст в аудиофайл с помощью библиотеки gTTS.
"""

from gtts import gTTS
import os


def text_to_speech(text: str, filename: str = "output.mp3") -> str:
    """
    Превращает переданный текст в аудиофайл.

    :param text: текст, который нужно озвучить
    :param filename: имя файла, куда сохранить аудио
    :return: путь к сохранённому файлу или пустая строка при ошибке
    """
    try:
        if not text.strip():
            print("Ошибка: текст пустой, нечего озвучивать.")
            return ""

        tts = gTTS(text=text, lang="ru")
        tts.save(filename)
        print(f"Аудиофайл успешно сохранён: {filename}")
        return filename

    except Exception as e:
        print(f"Ошибка при синтезе речи: {e}")
        return ""


def play_audio(filename: str) -> None:
    """
    Пытается воспроизвести аудиофайл штатными средствами ОС.
    Если не получится - просто сообщает, где лежит файл.
    """
    try:
        if os.name == "nt":  # Windows
            os.startfile(filename)
        elif os.uname().sysname == "Darwin":  # macOS
            os.system(f"afplay '{filename}'")
        else:  # Linux
            os.system(f"xdg-open '{filename}'")
    except Exception:
        print(f"Не удалось автоматически воспроизвести файл. Открой его вручную: {filename}")


if __name__ == "__main__":
    # Небольшой тест модуля отдельно от main.py
    sample_text = input("Введите текст для синтеза речи: ")
    saved_file = text_to_speech(sample_text, "test_tts.mp3")
    if saved_file:
        play_audio(saved_file)
