import argparse

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Обработка аудиофайла: усиление амплиту, обрезка и реверс.")
    parser.add_argument("--input", type=str, required=True, help="Путь к исходному аудиофайлу")
    parser.add_argument("--output", type=str, required=True, help="Путь сохранения обработанного аудиофайла")
    parser.add_argument("--gain", type=float, required=True, help="Коэффициент увеличения амплитуды")
    parser.add_argument("--start", type=float, required=True, help="Начало диапазона обрезки в секундах")
    parser.add_argument("--end", type=float, required=True, help="Конец диапазона обрезки в секундах")
    return parser.parse_args()

def main() -> None:
    args = parse_args()
    print(f"Входной файл: {args.input}")
    print(f"Выходной файл: {args.output}")
    print(f"Усиление амплитуды: {args.gain}")
    print(f"Диапазон обрезки: от {args.start} до {args.end}")

if __name__ == "__main__":
    main()