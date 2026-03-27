combustivel = input("Digite o tipo de combustível (gasolina, etanol, diesel): ")

if combustivel == "gasolina":
    print("Preço: R$ 5.50")
elif combustivel == "etanol":
    print("Preço: R$ 3.90")
elif combustivel == "diesel":
    print("Preço: R$ 6.00")
else:
    print("Tipo inválido")