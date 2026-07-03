"""
Модуль 3: Выделение акустических паттернов
Извлекает базовые акустические характеристики аудиофайла
с помощью библиотеки librosa: частоту дискретизации, длительность,
MFCC, приблизительную частоту основного тона, и строит спектрограмму.
"""

import librosa
import librosa.display
import numpy as np
import matplotlib.pyplot as plt


def analyze_audio(filename: str) -> dict:
    """
    Анализирует аудиофайл и возвращает базовые акустические характеристики.

    :param filename: путь к аудиофайлу
    :return: словарь с характеристиками (пустой словарь при ошибке)
    """
    try:
        # Загружаем аудио (y - сигнал, sr - частота дискретизации)
        y, sr_rate = librosa.load(filename, sr=None)

        duration = librosa.get_duration(y=y, sr=sr_rate)

        # MFCC - берём среднее значение по коэффициентам
        mfcc = librosa.feature.mfcc(y=y, sr=sr_rate, n_mfcc=13)
        mfcc_mean = np.mean(mfcc)

        # Приблизительная частота основного тона (pitch)
        pitches, magnitudes = librosa.piptrack(y=y, sr=sr_rate)
        pitch_values = pitches[magnitudes > np.median(magnitudes)]
        pitch_mean = float(np.mean(pitch_values)) if len(pitch_values) > 0 else 0.0

        result = {
            "sample_rate": sr_rate,
            "duration_sec": round(duration, 2),
            "mfcc_mean": round(float(mfcc_mean), 3),
            "pitch_mean_hz": round(pitch_mean, 2),
        }

        print("Результаты анализа аудио:")
        for key, value in result.items():
            print(f"  {key}: {value}")

        return result

    except FileNotFoundError:
        print(f"Файл не найден: {filename}")
        return {}
    except Exception as e:
        print(f"Ошибка при анализе аудио: {e}")
        return {}


def save_spectrogram(filename: str, output_image: str = "spectrogram.png") -> str:
    """
    Строит и сохраняет спектрограмму аудиофайла как картинку.

    :param filename: путь к аудиофайлу
    :param output_image: имя файла для сохранения картинки
    :return: путь к сохранённой картинке или пустая строка при ошибке
    """
    try:
        y, sr_rate = librosa.load(filename, sr=None)

        # Переводим сигнал в спектр в децибелах
        spectrogram = librosa.stft(y)
        spectrogram_db = librosa.amplitude_to_db(np.abs(spectrogram), ref=np.max)

        plt.figure(figsize=(10, 4))
        librosa.display.specshow(spectrogram_db, sr=sr_rate, x_axis="time", y_axis="hz")
        plt.colorbar(format="%+2.0f dB")
        plt.title("Спектрограмма")
        plt.tight_layout()
        plt.savefig(output_image)
        plt.close()

        print(f"Спектрограмма сохранена: {output_image}")
        return output_image

    except Exception as e:
        print(f"Ошибка при построении спектрограммы: {e}")
        return ""


if __name__ == "__main__":
    # Небольшой тест модуля отдельно от main.py
    path = input("Введите путь к аудиофайлу для анализа: ")
    analyze_audio(path)
    save_spectrogram(path)
