import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --- Исходные данные и коэффициенты ДПФ из первой работы (k = 0..50) ---
df = pd.read_csv("variant_12.csv")
T = df["traffic"].values
N = len(T)
max_k = 50

a = np.zeros(max_k + 1)
b = np.zeros(max_k + 1)
A = np.zeros(max_k + 1)

a[0] = (2 / N) * sum(T)
b[0] = 0
A[0] = a[0] / 2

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

# --- Часть 1. Комплексные коэффициенты c_k и ряд Лорана ---
# c_0 = a_0 / 2; для k > 0: c_k = (a_k - i*b_k) / 2
c = np.zeros(max_k + 1, dtype=complex)
c[0] = a[0] / 2
for k in range(1, max_k + 1):
    c[k] = (a[k] - 1j * b[k]) / 2

print("=== 1-2. Комплексные коэффициенты c_k и сравнение |c_k| с A_k ===")
for k in range(max_k + 1):
    mod_c = abs(c[k])
    ratio = A[k] / mod_c if mod_c != 0 else 0
    print(f"k = {k:2d} | c_k = {c[k].real:8.3f} {c[k].imag:+8.3f}i | |c_k| = {mod_c:7.3f} | A_k = {A[k]:7.3f} | A_k/|c_k| = {ratio:.2f}")

# 3. Ряд Лорана для первых 5 гармоник (k от -5 до 5)
print("\n=== 3. Ряд Лорана (первые 5 гармоник) ===")
parts = []
for k in range(-5, 6):
    if k == 0:
        parts.append(f"{c[0].real:.3f}")
    elif k > 0:
        ck = c[k]
        parts.append(f"({ck.real:.3f} {ck.imag:+.3f}i)*z^{k}")
    else:
        ck = (a[-k] + 1j * b[-k]) / 2   # для k < 0: c_k = (a_{|k|} + i*b_{|k|}) / 2
        parts.append(f"({ck.real:.3f} {ck.imag:+.3f}i)*z^({k})")

print("T(z) ≈ " + " +\n       ".join(parts))

# --- Часть 2. Цифровой фильтр H(z) и его устойчивость ---
k_anom = 3       # аномальная частота из первой работы
r = 0.95         # радиус полюсов (от 0.8 до 0.99)
w0 = 2 * math.pi * k_anom / N

# Нули (на единичной окружности) и полюса (внутри единичного круга)
z0 = complex(math.cos(w0), math.sin(w0))
z0_conj = z0.conjugate()
p0 = r * z0
p0_conj = p0.conjugate()

# Коэффициенты дроби H(z) = P(z) / Q(z)
# P(z) = (z - z0)(z - z0*) = z^2 - 2*cos(w0)*z + 1
# Q(z) = (z - p0)(z - p0*) = z^2 - 2*r*cos(w0)*z + r^2
p1 = -2 * math.cos(w0)
q1 = -2 * r * math.cos(w0)
q2 = r ** 2

print("\n=== Цифровой фильтр H(z) ===")
print(f"k_anom = {k_anom}, r = {r}, w0 = {w0:.5f} рад")
print(f"Нули:   z0 = {z0.real:.5f} + {z0.imag:.5f}i,  z0* = {z0_conj.real:.5f} - {abs(z0_conj.imag):.5f}i")
print(f"Полюса: p0 = {p0.real:.5f} + {p0.imag:.5f}i,  p0* = {p0_conj.real:.5f} - {abs(p0_conj.imag):.5f}i")
print(f"H(z) = (z^2 {p1:+.6f}*z + 1) / (z^2 {q1:+.6f}*z + {q2:.4f})")
print(f"Модуль полюсов: |p0| = |p0*| = {abs(p0):.2f} < 1 -> фильтр устойчив")

# График: единичная окружность, нули и полюса (общий вид + приближение)
theta = np.linspace(0, 2 * math.pi, 500)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))

# Левый график — вся единичная окружность
ax1.plot(np.cos(theta), np.sin(theta), "k-", label="Единичная окружность |z| = 1")
ax1.plot(r * np.cos(theta), r * np.sin(theta), "r--", label=f"Окружность |z| = {r}")
ax1.axhline(0, color="gray", linewidth=0.7)
ax1.axvline(0, color="gray", linewidth=0.7)
ax1.scatter([z0.real, z0_conj.real], [z0.imag, z0_conj.imag],
            s=70, facecolors="none", edgecolors="blue", linewidths=2, label="Нули z0, z0*")
ax1.scatter([p0.real, p0_conj.real], [p0.imag, p0_conj.imag],
            s=70, marker="x", color="red", linewidths=2, label="Полюса p0, p0*")
ax1.set_aspect("equal")
ax1.set_xlim(-1.2, 1.2)
ax1.set_ylim(-1.2, 1.2)
ax1.set_title("Комплексная плоскость (общий вид)")
ax1.set_xlabel("Re(z)")
ax1.set_ylabel("Im(z)")
ax1.grid(True)
ax1.legend(loc="lower left", fontsize=8)

# Правый график — приближение возле (1, 0), чтобы чётко видеть точки
ax2.plot(np.cos(theta), np.sin(theta), "k-", label="|z| = 1")
ax2.plot(r * np.cos(theta), r * np.sin(theta), "r--", label=f"|z| = {r}")
ax2.axhline(0, color="gray", linewidth=0.7)
ax2.scatter([z0.real, z0_conj.real], [z0.imag, z0_conj.imag],
            s=90, facecolors="none", edgecolors="blue", linewidths=2, label="Нули z0, z0*")
ax2.scatter([p0.real, p0_conj.real], [p0.imag, p0_conj.imag],
            s=90, marker="x", color="red", linewidths=2, label="Полюса p0, p0*")
ax2.set_aspect("equal")
ax2.set_xlim(0.90, 1.03)
ax2.set_ylim(-0.06, 0.06)
ax2.set_title("Приближение около точки (1, 0)")
ax2.set_xlabel("Re(z)")
ax2.set_ylabel("Im(z)")
ax2.grid(True)
ax2.legend(loc="center left", fontsize=8)

plt.tight_layout()
plt.savefig("task2_zeros_poles.png", dpi=150)
plt.show()
