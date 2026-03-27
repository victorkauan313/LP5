maior = None

for i in range(5):
    numero = int(input("Digite um número: "))
    
    if maior is None or numero > maior:
        maior = numero

print("O maior número é:", maior)