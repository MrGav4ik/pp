# Laboratorium: 08; Zadanie 04; Autor: Kudriavtsev Vitalii nr albumu 268940
# Oświadczam, że zadanie wykonałem samodzielnie.

import numpy as np
import matplotlib.pyplot as plt

count = {}

t1 = np.random.randint(1, 7, 1000)
t2 = np.random.randint(1, 7, 1000)

t_sum = t1 + t2

# print(np.sum(12 == t_sum))

# for i in t_sum:
#     count[i] = np.sum(i == t_sum)

plt.hist(t_sum, bins=20, edgecolor='black', alpha=0.7)
# plt.xlim(2, 12)
plt.show()

print(count.items())

print(t1)
print(t2)
print(t_sum)