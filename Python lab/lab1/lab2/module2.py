import argparse


def parse_args() -> argparse.Namespace:
    """
    Парсит аргументы командной строки.
    """
    parser = argparse.ArgumentParser(description="Парсер звуков с sound-effects.ru")
    
    parser.add_argument('--save_dir', type=str, required=True, help="Путь к папке для сохранения аудио")
    parser.add_argument('--csv_path', type=str, required=True, help="Путь к файлу аннотации (.csv)")
    parser.add_argument('--count', type=int, default=30, help="Количество аудиофайлов (по умолчанию 30)")
    
    return parser.parse_args()