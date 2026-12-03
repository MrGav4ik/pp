# Laboratorium: 08; Zadanie 04; Autor: Kudriavtsev Vitalii nr albumu 268940
# Oświadczam, że zadanie wykonałem samodzielnie.

import numpy as np
import matplotlib.pyplot as plt

t1 = np.random.randint(1, 7, 1000)
t2 = np.random.randint(1, 7, 1000)
t_sum = t1 + t2

for s in range(2, 13):
    print(f"Suma {s:2d}: {np.sum(t_sum == s)} razy")

plt.hist(t_sum, bins=np.arange(1.5, 13.5, 1), edgecolor='black', alpha=0.7)
plt.xlabel("Suma oczek")
plt.ylabel("Liczba wystąpień")
plt.title("Histogram sum 1000 rzutów dwiema kostkami")
plt.xticks(range(2, 13))

plt.show()