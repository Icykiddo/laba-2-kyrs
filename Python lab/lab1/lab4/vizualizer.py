import os
import matplotlib.pyplot as plt
import pandas as pd


def plot_duration_histogram(
    df: pd.DataFrame,
    output_path: str,
    bins: int = 15,
) -> None:
    """Создаёт, сохраняет и отображает гистограмму по колонке duration."""
    if df.empty:
        raise ValueError("Невозможно построить гистограмму: таблица пуста.")

    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(
        df["duration"],
        bins=bins,
        color="steelblue",
        edgecolor="black",
        alpha=0.85,
    )
    ax.set_title("Распределение длительности аудиофайлов")
    ax.set_xlabel("Длительность, с")
    ax.set_ylabel("Количество файлов")
    ax.grid(axis="y", linestyle="--", alpha=0.7)

    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.show()
    plt.close(fig)
