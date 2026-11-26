# Laboratorium: 07; Zadanie 06; Autor: Kudriavtsev Vitalii nr albumu 268940
# Oświadczam, że zadanie wykonałem samodzielnie.

def rate_password(password):
    points = 0

    if len(password) >= 8:
        points += 1

    if any(symbol.isupper() for symbol in password):
        points += 1
    
    if any(symbol.islower() for symbol in password):
        points += 1

    if any(symbol.isdigit() for symbol in password):
        points += 1

    if any(not symbol.isalnum() for symbol in password):
        points += 1


    if points <= 2:
        return "słabe"

    elif points in range(3,5):
        return "średnie"

    elif points == 5:
        return "silne"


while True:
    password = input("Podaj hasło: ")
    rate = rate_password(password)
    
    print(f"Hasło jest {rate}")

    if rate == 'silne':
        break