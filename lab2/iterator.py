"""
Модуль с итератором для перебора путей к файлам из CSV-аннотации.
"""

import csv


class PathsIterator:
    """
    Итератор по путям к скачанным аудиофайлам.
    """

    def __init__(self, csv_path: str) -> None:
        """
        Инициализирует итератор, считывая пути из CSV-файла аннотации.
        """
        self.paths: list[str] = []
        self.index: int = 0

        try:
            with open(csv_path, mode='r', encoding='utf-8') as file:
                reader = csv.reader(file)
                next(reader, None) 
                for row in reader:
                    if row:
                        self.paths.append(row[0])
        except FileNotFoundError:
            print(f"Ошибка: файл аннотации '{csv_path}' не найден.")
        except OSError as error:
            print(f"Ошибка при чтении файла аннотации: {error}")

    def __iter__(self) -> 'PathsIterator':
        """
        Возвращает экземпляр итератора.
        """
        return self

    def __next__(self) -> str:
        """
        Возвращает следующий путь к файлу или вызывает StopIteration.
        """
        if self.index < len(self.paths):
            path = self.paths[self.index]
            self.index += 1
            return path
        raise StopIteration