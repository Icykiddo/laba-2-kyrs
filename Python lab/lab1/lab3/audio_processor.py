"""Модуль для загрузки, анализа, обработки и сохранения аудиофайлов."""

import os 
import numpy as np
import soundfile as sf

class AudioProcessor:
    """Класс для загрузки, анализа, обработки и сохранения аудиофайлов."""
    def __init__(self, file_path: str) -> None:
        """Инициализирует объект и загружает аудиофайл в память.

        Args:
            file_path (str): Путь к исходному аудиофайлу.
        """
        self.file_path = file_path
        self.original_data, self.samplerate = sf.read(file_path)
        self.processed_data = self.original_data.copy()

    def print_info(self) -> None:
        """Выводит в консоль основные характеристики исходного аудиофайла."""
        num_samples = self.original_data.shape[0]
        channels = 1 if self.original_data.ndim == 1 else self.original_data.shape[1]
        duration = num_samples / self.samplerate
        print("=== Характеристики исходного аудио ===")
        print(f"Размер массива (shape): {self.original_data.shape}")
        print(f"Количество сэмплов: {num_samples}")
        print(f"Каналы: {channels} ({'моно' if channels == 1 else 'стерео'})")
        print(f"Частота дискретизации: {self.samplerate} Гц")
        print(f"Длительность: {duration:.2f} сек")

    def increase_amplitude(self, factor: float) -> None:
        """Увеличивает амплитуду сигнала с ограничением в пределах [-1.0, 1.0].

        Args:
            factor (float): Коэффициент усиления амплитуды (должен быть > 0).

        Raises:
            ValueError: Если переданный коэффициент меньше или равен 0.
        """
        if factor <= 0:
            raise ValueError("Коэффициент увеличения амплитуды должен быть больше 0.")
        self.processed_data = np.clip(self.processed_data * factor, -1.0, 1.0)

    def trim(self, start_sec: float, end_sec: float) -> None:
        """Обрезает аудиосигнал по заданному временному интервалу.

        Args:
            start_sec (float): Начало отрезка в секундах.
            end_sec (float): Конец отрезка в секундах.

        Raises:
            ValueError: Если границы интервала некорректны или начало
                превышает длительность аудио.
        """
        duration = len(self.processed_data) / self.samplerate
        if start_sec < 0 or end_sec <= start_sec:
           raise ValueError("Некорректный диапазон обрезки: нужно 0 <= start < end.")
        if start_sec >= duration:
           raise ValueError(f"Начало обрезки ({start_sec} с) превышает длину аудио ({duration:.2f} с).")
        start_idx = int(start_sec * self.samplerate)
        end_idx = min(int(end_sec * self.samplerate), len(self.processed_data))
        self.processed_data = self.processed_data[start_idx:end_idx]

    def reverse(self) -> None:
        """Разворачивает обработанный аудиосигнал в обратном направлении."""
        self.processed_data = self.processed_data[::-1].copy()

    def save(self, output_path: str) -> None:
        """Сохраняет обработанный аудиосигнал на диск.

        Если родительская директория не существует, она создаётся автоматически.

        Args:
            output_path (str): Путь для сохранения итогового аудиофайла.
        """
        directory = os.path.dirname(output_path)
        if directory:
            os.makedirs(directory, exist_ok=True)

        sf.write(output_path, self.processed_data, self.samplerate)
        print(f"Результат сохранён в: {output_path}")