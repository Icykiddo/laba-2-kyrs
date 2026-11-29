"""Точка входа для консольной утилиты обработки и визуализации аудиофайлов."""

import argparse
import soundfile as sf
import audio_processor
import visualizer



def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки.

    Returns:
        argparse.Namespace: Объект с параметрами запуска (input, output,
            gain, start, end).
    """
    parser = argparse.ArgumentParser(description="Обработка аудиофайла: усиление амплиту, обрезка и реверс.")
    parser.add_argument("--input", type=str, required=True, help="Путь к исходному аудиофайлу")
    parser.add_argument("--output", type=str, required=True, help="Путь сохранения обработанного аудиофайла")
    parser.add_argument("--gain", type=float, required=True, help="Коэффициент увеличения амплитуды")
    parser.add_argument("--start", type=float, required=True, help="Начало диапазона обрезки в секундах")
    parser.add_argument("--end", type=float, required=True, help="Конец диапазона обрезки в секундах")
    return parser.parse_args()

def main() -> None:
    """Запускает полный цикл обработки аудиофайла и выводит сравнительный график."""
    args = parse_args()
    try:
        processor = audio_processor.AudioProcessor(args.input)
        processor.print_info()
        processor.increase_amplitude(args.gain)
        processor.trim(args.start, args.end)
        processor.reverse()

        new_duration = len(processor.processed_data) / processor.samplerate
        print("\n=== Характеристики после обработки ===")
        print(f"Новый размер массива (shape): {processor.processed_data.shape}")
        print(f"Новая длительность: {new_duration:.2f} сек")

        processor.save(args.output)

        visualizer.plot_audio_comparison(original=processor.original_data, processed=processor.processed_data, samplerate=processor.samplerate)

    except (FileNotFoundError, sf.LibsndfileError, OSError) as error:
        print(f"Ошибка при работе с файлом: {error}")
    except ValueError as error:
        print(f"Ошибка в параметрах обработки: {error}")

if __name__ == "__main__":
    main()