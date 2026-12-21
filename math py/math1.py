import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --- Шаг 1. Загрузка данных и график исходного трафика ---
df = pd.read_csv("variant_12.csv")
t = df["index"].values
T = df["traffic"].values
N = len(T)

print("=== Шаг 1. Исходные данные ===")
print(f"Количество точек N = {N}")
print(f"Средний трафик = {np.mean(T):.2f} пак/с")
print(f"Минимум = {np.min(T):.2f}, Максимум = {np.max(T):.2f} пак/с")

plt.figure(figsize=(10, 4))
plt.plot(t, T, label="Исходный трафик")
plt.axhline(np.mean(T), color="red", linestyle="--", label=f"Средний уровень ({np.mean(T):.2f})")
plt.title("Шаг 1. Сетевой трафик (Вариант 12)")
plt.xlabel("Время (index)")
plt.ylabel("Трафик (пакетов/с)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("graph1_traffic.png")
plt.show()

# --- Шаг 2. Ручной расчёт коэффициентов Фурье (k = 0..50, без FFT) ---
max_k = 50
a = np.zeros(max_k + 1)
b = np.zeros(max_k + 1)
A = np.zeros(max_k + 1)

# Постоянная составляющая (k = 0)
a0_half = sum(T) / N      # среднее значение a_0 / 2
a[0] = 2 * a0_half
b[0] = 0
A[0] = a0_half

# Гармоники k = 1..50
for k in range(1, max_k + 1):
    sum_cos = 0
    sum_sin = 0
    for j in range(N):
        angle = 2 * math.pi * k * j / N
        sum_cos += T[j] * math.cos(angle)
        sum_sin += T[j] * math.sin(angle)
    a[k] = (2 / N) * sum_cos
    b[k] = (2 / N) * sum_sin
    A[k] = math.sqrt(a[k] ** 2 + b[k] ** 2)

print("\n=== Шаг 2. Коэффициенты ДПФ (k = 0..50) ===")
for k in range(max_k + 1):
    print(f"k = {k:2d} | a_k = {a[k]:8.2f} | b_k = {b[k]:8.2f} | A_k = {A[k]:8.2f}")

# --- Шаг 3 и 4. Построение спектра и поиск пиков ---
ks = np.arange(1, max_k + 1)   # номера гармоник от 1 до 50 (без k = 0)
amps = A[1:]                   # амплитуды A_1 .. A_50

# Порог по правилу 3 сигм: среднее + 3 стандартных отклонения
threshold = np.mean(amps) + 3 * np.std(amps)

peaks = []
for k in ks:
    if A[k] > threshold:
        peaks.append(int(k))

print("\n=== Шаг 3. Амплитудный спектр ===")
print(f"\nСредняя амплитуда (k=1..50): {np.mean(amps):.2f}")
print(f"Порог для пиков: {threshold:.2f}")
print(f"Найденные пики (k): {peaks}")
for k in peaks:
    print(f"  k = {k}: A_{k} = {A[k]:.2f} пак/с, период = {N / k:.2f} точек")

plt.figure(figsize=(10, 4))
plt.bar(ks, amps)
plt.axhline(threshold, color="red", linestyle="--", label=f"Порог = {threshold:.2f}")
plt.title("Шаг 3. Амплитудный спектр (k = 1..50)")
plt.xlabel("Номер гармоники k")
plt.ylabel("Амплитуда A_k (пакетов/с)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("graph2_spectrum.png", dpi=150)
plt.show()

# --- Шаг 5. Тригонометрический многочлен для K = 2 и K = 20 ---
def trig_poly(a, b, N, K):
    result = np.zeros(N)
    for t_i in range(N):
        val = a[0] / 2
        for k in range(1, K + 1):
            angle = 2 * math.pi * k * t_i / N
            val += a[k] * math.cos(angle) + b[k] * math.sin(angle)
        result[t_i] = val
    return result

approx_2 = trig_poly(a, b, N, 2)
approx_20 = trig_poly(a, b, N, 20)

# Простая оценка точности: средняя ошибка (на сколько пак/с в среднем ошибаемся)
err_2 = np.mean(np.abs(T - approx_2))
err_20 = np.mean(np.abs(T - approx_20))
print(f"\nСредняя ошибка при K = 2:  {err_2:.2f} пак/с")
print(f"Средняя ошибка при K = 20: {err_20:.2f} пак/с")

plt.figure(figsize=(10, 4.5))
plt.plot(t, T, color="lightgray", label="Исходный трафик")
plt.plot(t, approx_2, color="orange", linestyle="--", linewidth=2, label="Приближение K = 2")
plt.plot(t, approx_20, color="red", linewidth=2, label="Приближение K = 20")
plt.title("Шаг 5. Сравнение приближений K = 2 и K = 20")
plt.xlabel("Время (index)")
plt.ylabel("Трафик (пакетов/с)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("graph3_approx.png")
plt.show()
