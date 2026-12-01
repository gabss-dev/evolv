import json

def cadastrar_projeto():
    nome = input("Nome do projeto: ")
    descricao = input("Descrição do projeto: ")
    tecnologia = input("Tecnologia utilizada: ")
    if nome == "" or descricao == "" or tecnologia == "":
        print("Preencha todos os campos!")
        return
    projeto = {
        "nome": nome,
        "descricao": descricao,
        "tecnologia": tecnologia,
        "status": "Planejado",
        "progresso": 0
    }
    projetos.append(projeto)
    salvar_projetos()
    print("Projeto cadastrado com sucesso.")

def atualizar_progresso():
    if len(projetos) == 0:
        print("Nenhum projeto cadastrado.")
        return
    for indice, projeto in enumerate(projetos, start=1):
        print(indice, "-", projeto["nome"])
    try:
        numero = int(input("Qual projeto deseja atualizar? "))
    except ValueError:
        print("Digite um número válido!")
        return
    if numero < 1 or numero > len(projetos):
        print("Projeto não encontrado.")
        return
    projeto = projetos[numero - 1]
    try:
        progresso = int(input("Novo progresso (0 a 100): "))
    except ValueError:
        print("Digite um número válido!")
        return
    if progresso < 0 or progresso > 100:
        print("Progresso inválido!")
        return
    projeto["progresso"] = progresso
    if progresso == 0:
        projeto["status"] = "Planejado"
    elif progresso == 100:
        projeto["status"] = "Concluído"
    else:
        projeto["status"] = "Em andamento"
    salvar_projetos()
    print("Progresso atualizado com sucesso!")

def carregar_projetos():
    try:
        with open("projetos.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []

def listar_projetos():
    if len(projetos) == 0:
        print("Nenhum projeto cadastrado.")
        return
    for projeto in projetos:
        print("Nome:", projeto["nome"])
        print("Descrição:", projeto["descricao"])
        print("Tecnologia:", projeto["tecnologia"])
        print("Status:", projeto["status"])
        print("Progresso:", projeto["progresso"], "%")
        print("--------------------")

def salvar_projetos():
    with open("projetos.json", "w", encoding="utf-8") as arquivo:
        json.dump(projetos, arquivo, ensure_ascii=False, indent=4)
projetos = carregar_projetos()