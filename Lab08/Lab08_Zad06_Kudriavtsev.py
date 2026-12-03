# Laboratorium: 08; Zadanie 06; Autor: Kudriavtsev Vitalii nr albumu 268940
# Oświadczam, że zadanie wykonałem samodzielnie.

import numpy as np
import matplotlib.pyplot as plt

a = float(input("Podaj a (a != 0): "))
while a == 0:
    print("Współczynnik 'a' musi być różny od 0.")
    a = float(input("Podaj a (a != 0): "))

b = float(input("Podaj b: "))
c = float(input("Podaj c: "))

x = np.linspace(-10, 10, 400)
y = a * x**2 + b * x + c

plt.plot(x, y, "b-", label=f"f(x) = {a}x² + {b}x + {c}")
plt.axhline(0, color="black", linewidth=1)

discriminant = b**2 - 4 * a * c
if discriminant > 0:
    x1 = (-b - np.sqrt(discriminant)) / (2 * a)
    x2 = (-b + np.sqrt(discriminant)) / (2 * a)
    print(f"Dwa miejsca zerowe: x1 = {x1:.2f}, x2 = {x2:.2f}")
    plt.scatter([x1, x2], [0, 0], color="red", zorder=5, label="Miejsca zerowe")
elif discriminant == 0:
    x0 = -b / (2 * a)
    print(f"Jedno miejsce zerowe: x0 = {x0:.2f}")
    plt.scatter([x0], [0], color="red", zorder=5, label="Miejsce zerowe")
else:
    print("Brak miejsc zerowych.")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Wykres funkcji kwadratowej")
plt.legend()
plt.grid(True)

plt.show()