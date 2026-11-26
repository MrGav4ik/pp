# Laboratorium: 08; Zadanie 01; Autor: Kudriavtsev Vitalii nr albumu 268940
# Oświadczam, że zadanie wykonałem samodzielnie.

import numpy as np

table = np.random.randint(10, 51, 15)

t_min = table.min()
t_max = table.max()
t_mean = table.mean()
t_sum = table.sum()


t_square = table ** 2


print(f"Wartość minimalna: {t_min}")
print(f"Wartość maksymalna: {t_max}")
print(f"Wartość średnia: {t_mean}")
print(f"Suma: {t_sum}")

print(table)
print(t_square)
