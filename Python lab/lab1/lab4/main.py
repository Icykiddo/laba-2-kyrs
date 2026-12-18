import argparse
import pandas as pd
import soundfile as sf

from dataframe_utils import (
    add_duration_column,
    create_dataframe,
    filter_by_duration,
    save_dataframe,
    sort_by_duration,
)
from visualizer import plot_duration_histogram


def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        description="Анализ длительности аудиофайлов с помощью pandas и matplotlib."
    )
    parser.add_argument(
        "--input_csv",
        type=str,
        required=True,
        help="Путь к файлу аннотации из 2-й лабораторной работы",
    )
    parser.add_argument(
        "--output_csv",
        type=str,
        default="results/sorted_dataset.csv",
        help="Путь для сохранения итогового DataFrame",
    )
    parser.add_argument(
        "--filtered_csv",
        type=str,
        default="results/filtered_dataset.csv",
        help="Путь для сохранения отфильтрованного DataFrame",
    )
    parser.add_argument(
        "--output_plot",
        type=str,
        default="results/duration_histogram.png",
        help="Путь для сохранения гистограммы",
    )
    parser.add_argument(
        "--min_duration",
        type=float,
        default=1.0,
        help="Минимальная длительность для фильтрации (сек)",
    )
    parser.add_argument(
        "--max_duration",
        type=float,
        default=10.0,
        help="Максимальная длительность для фильтрации (сек)",
    )
    parser.add_argument(
        "--descending",
        action="store_true",
        help="Сортировать по убыванию длительности (по умолчанию — по возрастанию)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    try:
        # 1–2. Загрузка аннотации и именование колонок
        df = create_dataframe(args.input_csv)

        # 3. Добавление колонки с длительностью каждого аудиофайла
        df = add_duration_column(df)
        print("Исходный DataFrame с длительностью:")
        print(df.head(), "\n")

        # 4. Сортировка по длительности
        sorted_df = sort_by_duration(df, ascending=not args.descending)
        print("Отсортированный DataFrame:")
        print(sorted_df.head(), "\n")

        # 5. Фильтрация по длительности
        filtered_df = filter_by_duration(
            sorted_df,
            args.min_duration,
            args.max_duration,
        )
        print(
            f"Отфильтрованный DataFrame "
            f"({args.min_duration}–{args.max_duration} с): "
            f"найдено {len(filtered_df)} файлов"
        )
        print(filtered_df.head(), "\n")

        # 7 (часть 1). Сохранение датафреймов в файлы
        save_dataframe(sorted_df, args.output_csv)
        save_dataframe(filtered_df, args.filtered_csv)
        print(f"Отсортированный DataFrame сохранён в: {args.output_csv}")
        print(f"Отфильтрованный DataFrame сохранён в: {args.filtered_csv}")

        # 6 и 7 (часть 2). Гистограмма строго для ВСЕХ отсортированных данных + сохранение
        plot_duration_histogram(sorted_df, args.output_plot)
        print(f"Гистограмма сохранена в: {args.output_plot}")

    except ValueError as error:
        print(f"Ошибка в параметрах или данных: {error}")
    except (
        FileNotFoundError,
        sf.LibsndfileError,
        pd.errors.EmptyDataError,
        OSError,
    ) as error:
        print(f"Ошибка при работе с файлами: {error}")


if __name__ == "__main__":
    main()
