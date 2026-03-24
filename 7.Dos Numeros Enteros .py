num1 = int(input("Introduce el primer número entero (distinto de 0): "))
num2 = int(input("Introduce el segundo número entero (distinto de 0): "))

if num1 == 0 or num2 == 0:
    print("Error: Ningún número puede ser 0.")

else:
    print(f"\nResultados con {num1} y {num2}:")
    print(f"Suma: {num1} + {num2} = {num1 + num2}")
    print(f"Resta: {num1} - {num2} = {num1 - num2}")
    print(f"Multiplicación: {num1} * {num2} = {num1 * num2}")
    print(f"División: {num1} / {num2} = {num1 / num2:.2f}")