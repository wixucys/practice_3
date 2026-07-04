"""
Тест модуля акустического анализа
Проверяет извлечение характеристик и построение спектрограммы
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from audio_analysis import analyze_audio, save_spectrogram

def test_audio_analysis():
    print("\n" + "="*50)
    print("ТЕСТ: Акустический анализ")
    print("="*50)
    
    # Проверяем наличие тестового файла
    test_file = "/Users/sleepy13/Desktop/projects/practice_3/tests/povernite-nalevo.wav"
    
    if not os.path.exists(test_file):
        print(f"\n[ОШИБКА] Файл {test_file} не найден")
        print(f"Для теста используйте любой аудиофайл")
        print("Переименуйте его в test_audio.wav или измените путь в коде")
        print("  СТАТУС: НЕ ВЫПОЛНЕН")
        return False
    
    # Тест 1: Извлечение характеристик
    print(f"\n[1] Извлечение характеристик из {test_file}...")
    result = analyze_audio(test_file)
    
    if result:
        print("  РЕЗУЛЬТАТ: Характеристики извлечены успешно:")
        print(f"    - Частота дискретизации: {result.get('sample_rate')} Гц")
        print(f"    - Длительность: {result.get('duration_sec')} сек")
        print(f"    - Среднее MFCC: {result.get('mfcc_mean')}")
        print(f"    - Средняя частота основного тона: {result.get('pitch_mean_hz')} Гц")
        print("  СТАТУС: ПРОЙДЕН")
    else:
        print("  РЕЗУЛЬТАТ: Не удалось извлечь характеристики")
        print("  СТАТУС: НЕ ПРОЙДЕН")
        return False
    
    # Тест 2: Построение спектрограммы
    print(f"\n[2] Построение спектрограммы из {test_file}...")
    output_image = "test_spectrogram.png"
    result_file = save_spectrogram(test_file, output_image)
    
    if result_file and os.path.exists(result_file):
        file_size = os.path.getsize(result_file)
        print(f"  РЕЗУЛЬТАТ: Спектрограмма построена успешно")
        print(f"  Размер файла: {file_size} байт")
        print(f"  Имя файла: {output_image}")
        print("  СТАТУС: ПРОЙДЕН")
        return True
    else:
        print("  РЕЗУЛЬТАТ: Не удалось построить спектрограмму")
        print("  СТАТУС: НЕ ПРОЙДЕН")
        return False

if __name__ == "__main__":
    test_audio_analysis()