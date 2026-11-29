"""
Модуль для создания CSV-аннотации к скачанным файлам.
"""

import csv
import os


def create_annotation(csv_path: str, paths: list[tuple[str, str]]) -> None:
    """
    Записывает абсолютные и относительные пути файлов в CSV-таблицу.

    Аргументы:
        csv_path (str): Путь для сохранения CSV-файла.
        paths (list[tuple[str, str]]): Список кортежей (абсолютный_путь, относительный_путь).
    """
    try:
        directory = os.path.dirname(csv_path)
        if directory:
            os.makedirs(directory, exist_ok=True)

        with open(csv_path, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            
            writer.writerow(["Absolute Path", "Relative Path"])
            
            writer.writerows(paths)
            
        print(f"Аннотация успешно сохранена в {csv_path}")

    except OSError as error:
        print(f"Ошибка при записи CSV-файла: {error}")