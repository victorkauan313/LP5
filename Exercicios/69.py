# 69 - Jogo da Velha melhorado
def criar_tabuleiro():
    return [" " for _ in range(9)]

def mostrar_tabuleiro(tabuleiro):
    print()
    print(tabuleiro[0], "|", tabuleiro[1], "|", tabuleiro[2])
    print("--+---+--")
    print(tabuleiro[3], "|", tabuleiro[4], "|", tabuleiro[5])
    print("--+---+--")
    print(tabuleiro[6], "|", tabuleiro[7], "|", tabuleiro[8])
    print()

def verificar_vitoria(tabuleiro, simbolo):
    # todas combinações de vitória
    vitorias = [
        [0,1,2],[3,4,5],[6,7,8],  # linhas
        [0,3,6],[1,4,7],[2,5,8],  # colunas
        [0,4,8],[2,4,6]           # diagonais
    ]
    return any(all(tabuleiro[i] == simbolo for i in combo) for combo in vitorias)

def jogo_da_velha():
    tabuleiro = criar_tabuleiro()
    jogador = "X"
    
    for turno in range(9):
        mostrar_tabuleiro(tabuleiro)
        
        # entrada válida
        while True:
            try:
                pos = int(input(f"Jogador {jogador}, escolha uma posição (1-9): ")) - 1
                if pos < 0 or pos > 8:
                    print("Posição inválida, escolha entre 1 e 9")
                elif tabuleiro[pos] != " ":
                    print("Posição já ocupada, tente novamente")
                else:
                    break
            except ValueError:
                print("Digite um número válido")
        
        tabuleiro[pos] = jogador
        
        if verificar_vitoria(tabuleiro, jogador):
            mostrar_tabuleiro(tabuleiro)
            print(f"Jogador {jogador} venceu!")
            return
        
        jogador = "O" if jogador == "X" else "X"
    
    mostrar_tabuleiro(tabuleiro)
    print("Empate!")

# loop de novas partidas
while True:
    jogo_da_velha()
    resp = input("Deseja jogar novamente? (s/n): ").lower()
    if resp != "s":
        print("Programa encerrado")
        break