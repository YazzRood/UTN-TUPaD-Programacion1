import math

radio = float(input("Por favor, ingresa el radio del criculo: "))

area = math.pi * radio ** 2
perimetro = 2 * math.pi * radio

print(f"El área del circulo es: {area: .2f}")
print(f"El perimetro del circulo es: {perimetro: .2f}")