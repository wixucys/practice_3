"""
Тест модуля синтеза речи (TTS)
Проверяет создание аудиофайла из текста
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tts_module import text_to_speech

def test_tts():
    print("\n" + "="*50)
    print("ТЕСТ: Синтез речи")
    print("="*50)
    
    text = "Привет, это тест синтеза речи."
    filename = "test_tts_output.mp3"
    
    result = text_to_speech(text, filename)
    
    if result and os.path.exists(filename):
        file_size = os.path.getsize(filename)
        print(f"  РЕЗУЛЬТАТ: Файл создан успешно")
        print(f"  Размер файла: {file_size} байт")
        print(f"  Имя файла: {filename}")
        print("  СТАТУС: ПРОЙДЕН")
        return True
    else:
        print("  РЕЗУЛЬТАТ: Ошибка при создании файла")
        print("  СТАТУС: НЕ ПРОЙДЕН")
        return False

if __name__ == "__main__":
    test_tts()