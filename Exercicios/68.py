alunos = []
ultima_matricula = 0

def gerar_matricula():
    global ultima_matricula
    ultima_matricula += 1
    return ultima_matricula

def cadastrar_aluno():
    nome = input("Nome: ")
    email = input("Email: ")
    nascimento = input("Data de nascimento (DD/MM/AAAA): ")
    matricula = gerar_matricula()
    alunos.append({
        "matricula": matricula,
        "nome": nome,
        "email": email,
        "nascimento": nascimento
    })
    print("Aluno cadastrado com matrícula:", matricula)

def listar_alunos():
    for aluno in alunos:
        print(aluno)

def atualizar_aluno():
    m = int(input("Digite a matrícula do aluno: "))
    for aluno in alunos:
        if aluno["matricula"] == m:
            aluno["nome"] = input("Novo nome: ")
            aluno["email"] = input("Novo email: ")
            aluno["nascimento"] = input("Nova data de nascimento: ")
            print("Aluno atualizado!")
            return
    print("Matrícula não encontrada")

def remover_aluno():
    m = int(input("Digite a matrícula do aluno: "))
    for aluno in alunos:
        if aluno["matricula"] == m:
            alunos.remove(aluno)
            print("Aluno removido!")
            return
    print("Matrícula não encontrada")

while True:
    print("\nMenu: 1-Cadastrar 2-Atualizar 3-Remover 4-Listar 0-Sair")
    opc = input("Escolha uma opção: ")
    
    if opc == "1":
        cadastrar_aluno()
    elif opc == "2":
        atualizar_aluno()
    elif opc == "3":
        remover_aluno()
    elif opc == "4":
        listar_alunos()
    elif opc == "0":
        print("Programa encerrado")
        break
    else:
        print("Opção inválida")