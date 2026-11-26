# Laboratorium: 08; Zadanie 03; Autor: Kudriavtsev Vitalii nr albumu 268940
# Oświadczam, że zadanie wykonałem samodzielnie.

import numpy as np
import matplotlib.pyplot as plt

grades = np.random.randint(2, 6, 5)
students = ["Student 1", "Student 2", "Student 3", "Student 4", "Student 5"]
x_pos = np.arange(len(students))
print(x_pos)


fig, ax = plt.subplots()

ax.bar(x_pos, grades)
ax.set_xticks(grades, labels=students)
ax.set_ylim(0, 5)
ax.set_ylabel("Ocena")

plt.show()