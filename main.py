"""
Главный модуль приложения.
Консольное меню, объединяющее три модуля:
1. Синтез речи
2. Распознавание речи
3. Акустический анализ
"""

from tts_module import text_to_speech, play_audio
from stt_module import speech_to_text_from_file, speech_to_text_from_microphone
from audio_analysis import analyze_audio, save_spectrogram


def show_menu() -> None:
    print("\n===== ГЛАВНОЕ МЕНЮ =====")
    print("1 - Синтез речи (текст в аудио)")
    print("2 - Распознавание речи (аудио в текст)")
    print("3 - Анализ аудио (акустические характеристики)")
    print("4 - Выход")


def handle_tts() -> None:
    text = input("Введите текст для синтеза речи: ")
    filename = input("Имя файла для сохранения (Enter = output.mp3): ") or "output.mp3"
    saved_file = text_to_speech(text, filename)
    if saved_file:
        answer = input("Воспроизвести файл? (y/n): ")
        if answer.lower() == "y":
            play_audio(saved_file)


def handle_stt() -> None:
    print("Источник звука:")
    print("  f - файл (.wav)")
    print("  m - микрофон")
    choice = input("Выбор: ")

    if choice.lower() == "f":
        filename = input("Введите путь к .wav файлу: ")
        speech_to_text_from_file(filename)
    elif choice.lower() == "m":
        speech_to_text_from_microphone()
    else:
        print("Некорректный выбор.")


def handle_analysis() -> None:
    filename = input("Введите путь к аудиофайлу для анализа: ")
    analyze_audio(filename)

    answer = input("Построить и сохранить спектрограмму? (y/n): ")
    if answer.lower() == "y":
        save_spectrogram(filename)


def main() -> None:
    while True:
        show_menu()
        choice = input("Выберите действие: ")

        if choice == "1":
            handle_tts()
        elif choice == "2":
            handle_stt()
        elif choice == "3":
            handle_analysis()
        elif choice == "4":
            print("Выход из программы.")
            break
        else:
            print("Некорректный ввод, попробуйте ещё раз.")


if __name__ == "__main__":
    main()
