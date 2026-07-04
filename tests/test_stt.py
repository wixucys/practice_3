"""
Тест модуля распознавания речи (STT)
Проверяет распознавание текста из аудиофайла
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from stt_module import speech_to_text_from_file

def test_stt():
    print("\n" + "="*50)
    print("ТЕСТ: Распознавание речи")
    print("="*50)
    
    test_file = "/Users/sleepy13/Desktop/projects/practice_3/tests/povernite-nalevo.wav"
    
    if not os.path.exists(test_file):
        print(f"\n[ОШИБКА] Файл {test_file} не найден")
        print(f"Для теста создайте WAV файл с речью и назовите его {test_file}")
        print("  СТАТУС: НЕ ВЫПОЛНЕН")
        return False
    
    print(f"\n[1] Распознавание из файла {test_file}...")
    
    text = speech_to_text_from_file(test_file)
    
    if text:
        print(f"  РЕЗУЛЬТАТ: Текст распознан успешно")
        print(f"  Распознанный текст: {text}")
        print("  СТАТУС: ПРОЙДЕН")
        return True
    else:
        print("  РЕЗУЛЬТАТ: Не удалось распознать речь")
        print("  СТАТУС: НЕ ПРОЙДЕН")
        return False

if __name__ == "__main__":
    test_stt()