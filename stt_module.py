"""
Модуль 2: Распознавание речи (Speech-to-Text)
Превращает аудио (файл или запись с микрофона) в текст
с помощью библиотеки SpeechRecognition и Google Web Speech API.
"""

import speech_recognition as sr


def speech_to_text_from_file(filename: str) -> str:
    """
    Распознаёт речь из аудиофайла (.wav).

    :param filename: путь к аудиофайлу
    :return: распознанный текст или пустая строка при ошибке
    """
    recognizer = sr.Recognizer()

    try:
        with sr.AudioFile(filename) as source:
            audio_data = recognizer.record(source)

        text = recognizer.recognize_google(audio_data, language="ru-RU")
        print(f"Распознанный текст: {text}")
        return text

    except sr.UnknownValueError:
        print("Не удалось распознать речь (звук неразборчив или пустой).")
        return ""
    except sr.RequestError as e:
        print(f"Ошибка сервиса распознавания: {e}")
        return ""
    except FileNotFoundError:
        print(f"Файл не найден: {filename}")
        return ""
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")
        return ""


def speech_to_text_from_microphone(duration_seconds: int = 5) -> str:
    """
    Записывает речь с микрофона и распознаёт её.

    :param duration_seconds: длительность записи в секундах
    :return: распознанный текст или пустая строка при ошибке
    """
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print(f"Говорите, идёт запись ({duration_seconds} сек)...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio_data = recognizer.listen(source, timeout=duration_seconds)

        text = recognizer.recognize_google(audio_data, language="ru-RU")
        print(f"Распознанный текст: {text}")
        return text

    except sr.UnknownValueError:
        print("Не удалось распознать речь.")
        return ""
    except sr.RequestError as e:
        print(f"Ошибка сервиса распознавания: {e}")
        return ""
    except Exception as e:
        print(f"Неожиданная ошибка (возможно, нет микрофона): {e}")
        return ""


if __name__ == "__main__":
    # Небольшой тест модуля отдельно от main.py
    choice = input("Распознать из файла (f) или с микрофона (m)? ")
    if choice.lower() == "f":
        path = input("Введите путь к .wav файлу: ")
        speech_to_text_from_file(path)
    else:
        speech_to_text_from_microphone()
