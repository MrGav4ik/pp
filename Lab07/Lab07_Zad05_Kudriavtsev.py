# Laboratorium: 07; Zadanie 05; Autor: Kudriavtsev Vitalii nr albumu 268940
# Oświadczam, że zadanie wykonałem samodzielnie.

numbers = []

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 1/2) + 1):
        if n % i == 0:
            return False

    return True

N = int(input("Wprowadż górną granice: "))

for i in range(2, N+1):
    if is_prime(i) == True:
        numbers.append(i)


print(numbers)