numero_secreto = 7  # você pode escolher outro número
while True:
    palpite = int(input("Adivinhe o número secreto (1 a 10): "))
    
    if palpite == numero_secreto:
        print("Parabéns! Você acertou!")
        break
    else:
        print("Errado, tente novamente.")