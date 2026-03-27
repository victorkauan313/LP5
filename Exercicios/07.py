nota = float(input("Digite uma nota de 0 a 10: "))

if nota < 4:
    print("Baixa")
elif nota < 7:
    print("Média")
else:
    print("Alta")