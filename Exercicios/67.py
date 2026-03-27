tabuleiro = [" " for _ in range(9)]

def mostrar_tabuleiro():
    print(tabuleiro[0], "|", tabuleiro[1], "|", tabuleiro[2])
    print("--+---+--")
    print(tabuleiro[3], "|", tabuleiro[4], "|", tabuleiro[5])
    print("--+---+--")
    print(tabuleiro[6], "|", tabuleiro[7], "|", tabuleiro[8])

def verificar_vitoria(simbolo):
    # todas combinações de vitória
    vitorias = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for combo in vitorias:
        if all(tabuleiro[i] == simbolo for i in combo):
            return True
    return False

jogador = "X"
for turno in range(9):
    mostrar_tabuleiro()
    pos = int(input(f"Jogador {jogador}, digite uma posição (1-9): ")) - 1
    if tabuleiro[pos] == " ":
        tabuleiro[pos] = jogador
    else:
        print("Posição já ocupada, tente novamente")
        turno -= 1
        continue
    
    if verificar_vitoria(jogador):
        mostrar_tabuleiro()
        print(f"Jogador {jogador} venceu!")
        break
    
    jogador = "O" if jogador == "X" else "X"
else:
    mostrar_tabuleiro()
    print("Empate!")