"""
Главный модуль программы для скачивания аудиофайлов, создания CSV-аннотации
и перебора путей с помощью итератора.
"""

import argparse
import annotation
import iterator
import scraper


def parse_args() -> argparse.Namespace:
    """
    Парсит аргументы командной строки.

    Возвращает:
        argparse.Namespace: Объект с разобранными аргументами.
    """
    parser = argparse.ArgumentParser(description="Скрипт для скачивания случайных звуков с sound-effects.ru")
    parser.add_argument("--save_dir", type=str, required=True, help="Путь к папке для сохранения аудиофайлов",)
    parser.add_argument("--csv_path", type=str, required=True, help="Путь к файлу аннотации (.csv)",)
    parser.add_argument("--count", type=int, default=30, help="Количество аудиофайлов для скачивания (по умолчанию 30)",)
    return parser.parse_args()


def main() -> None:
    """
    Запускает конвейер программы: парсинг аргументов, скачивание аудио,
    запись аннотации и проверку итератора.
    """
    args = parse_args()

    print("=== Запуск скачивания ===")
    audio_scraper = scraper.AudioScraper(save_dir=args.save_dir, target_count=args.count,)
    saved_paths = audio_scraper.download_sounds()

    if not saved_paths:
        print("Файлы не были скачаны, аннотация не создана.")
        return

    print(f"\nУспешно скачано файлов: {len(saved_paths)}")
    annotation.create_annotation(csv_path=args.csv_path, paths=saved_paths)

    print("\n=== Проверка итератора ===")
    paths_iter = iterator.PathsIterator(args.csv_path)
    for file_path in paths_iter:
        print(file_path)


if __name__ == "__main__":
    main()