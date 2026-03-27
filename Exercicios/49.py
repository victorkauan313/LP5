contador = 0

for i in range(7):
    numero = int(input("Digite um número: "))
    
    if numero > 10:
        contador = contador + 1

print("Quantidade maior que 10:", contador)