# Laboratorium: 08; Zadanie 03; Autor: Kudriavtsev Vitalii nr albumu 268940
# Oświadczam, że zadanie wykonałem samodzielnie.

import numpy as np
import matplotlib.pyplot as plt

grades = np.random.randint(2, 6, 5)
students = [f"Student {i}" for i in range(1, 6)]

plt.bar(students, grades)
plt.ylabel("Ocena")
plt.title("Oceny studentów")

plt.show()