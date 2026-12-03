# Laboratorium: 08; Zadanie 05; Autor: Kudriavtsev Vitalii nr albumu 268940
# Oświadczam, że zadanie wykonałem samodzielnie.

import numpy as np
import matplotlib.pyplot as plt

days = ["Pn", "Wt", "Śr", "Cz", "Pt", "So", "Nd"]
temperature = np.array([12, 15, 14, 18, 21, 19, 16])
avg = temperature.mean()

plt.plot(days, temperature, "b-o", label="Temperatura")
plt.axhline(avg, color="red", linestyle="--", label=f"Średnia ({avg:.2f} °C)")

plt.xlabel("Dzień tygodnia")
plt.ylabel("Temperatura [°C]")
plt.title("Temperatury w ciągu tygodnia")
plt.legend()
plt.grid(True)

plt.savefig("temperatury.png")
plt.show()