import os
import pandas as pd
import soundfile as sf

def create_dataframe(csv_path: str) -> pd.DataFrame:
     """Загружает CSV-аннотацию из 2-й лабы и задаёт имена колонок."""
     df = pd.read_csv(csv_path, usecols=[0, 1])
     df.columns = ["absolute_path", "relative_path"]
     return df

def calculate_duration(file_path: str) -> float:
    """Вычисляет длительность аудиофайла (длина массива / частота дискретизации)."""
    data, samplerate = sf.read(file_path)
    return len(data) / samplerate

def add_duration_column(df: pd.DataFrame) -> pd.DataFrame:
    """Добавляет колонку duration с длительностью каждого аудиофайла в секундах.""" 
    result_df = df.copy()
    result_df["duration"] = result_df["abso;ute_path"].apply(calculate_duration)
    return result_df

def sort_by_duration(df: pd.DataFrame, ascending: bool = True) -> pd.DataFrame:
    """Сортирует DataFrame по колонке duration."""
    return df.sort_values(by="duration", ascending=ascending).reset_index(drop=True)

def filter_by_duration(df: pd.DataFrame, min_duration: float, max_duration: float) -> pd.DataFrame:
    """Фильтрует DataFrame по диапазону длительности [min_duration, max_duration]."""
    if min_duration < 0 or max_duration < 0:
        raise ValueError("Границы длительности не могут быть отрицательными.")
    if min_duration > max_duration:
        raise ValueError("Минимальная длительность не может быть больше максимальной.")
    mask = (df["duration"] >= min_duration) & (df["duration"] <= max_duration)
    return df[mask].reset_index(drop=True)

def save_dataframe(df: pd.DataFrame, output_path: str) -> None:
    """Сохраняет DataFrame в CSV-файл."""
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    df.to_csv(output_path, index=False, encoding="utf-8")