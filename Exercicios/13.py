mes = int(input("Digite um mês (1 a 12): "))

if mes == 12 or mes == 1 or mes == 2:
    print("Verão")
elif mes >= 3 and mes <= 5:
    print("Outono")
elif mes >= 6 and mes <= 8:
    print("Inverno")
elif mes >= 9 and mes <= 11:
    print("Primavera")
else:
    print("Mês inválido")