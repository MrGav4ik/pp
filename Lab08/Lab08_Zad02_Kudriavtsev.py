# Laboratorium: 08; Zadanie 02; Autor: Kudriavtsev Vitalii nr albumu 268940
# Oświadczam, że zadanie wykonałem samodzielnie.

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(2 * -np.pi, 2* np.pi, 100)
y_sin = np.sin(x)
y_cos = np.cos(x)


plt.plot(x, y_sin, 'r-', label="f(x) = sin(x)")
plt.plot(x, y_cos, 'b--', label="f(x) = cos(x)")

plt.title("Wykres funkcji  f(x) = sin(x) oraz g(x) = cos(x)")
plt.xlabel("x")
plt.ylabel("y")

plt.legend()
plt.show()
