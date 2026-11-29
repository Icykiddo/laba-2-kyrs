import matplotlib.pyplot as plt
import numpy as np

def plot_waveform(ax: plt.Axes, data: np.ndarray, samplerate: int, title: str, color: str) -> None:
    duration = len(data) / samplerate
    time = np.linspace(0, duration, num=len(data))

    if data.ndim == 1:
        ax.plot(time, data, label="Моно", color=color, linewidth=0.7)
    else:
        ax.plot(time, data[:, 0], label="Левый канал", color=color, alpha=0.8,linewidth=0.7)
        ax.plot(time, data[:, 1], label="Правый канал", color="orange", alpha=0.6, linewidth=0.7)

    ax.title(title)
    ax.xlabel("Время (с)")
    ax.ylabel("Амплитуда")
    ax.ylim(-1.1, 1.1)
    ax.axhline(0, color="black", linewidth=0.5, linestyle="--")
    ax.grid(color="gray", linestyle="--", linewidth=0.5)
    ax.legend(loc="upper right")

def plot_audio_comparison(original: np.ndarray, processed: np.ndarray, samplerate: int) -> None:
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
    plot_waveform(ax1, original, samplerate, "Исходное аудио", color="blue")
    plot_waveform(ax2, processed, samplerate, "Обратное аудио", color="green")
    plt.tight_layout()
    plt.show()