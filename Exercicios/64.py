import random

numeros = [random.randint(1, 100) for _ in range(10)]

print("Números múltiplos de 3:")
for numero in numeros:
    if numero % 3 == 0:
        print(numero)