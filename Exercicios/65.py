numeros = []

for i in range(5):
    numero = int(input("Digite um número: "))
    numeros.append(numero)

print("Maior número:", max(numeros))
print("Menor número:", min(numeros))