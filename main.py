import json
opcao = ""
materias = []
try:
    with open("materias.json", "r", encoding="utf-8") as arquivo:
        materias = json.load(arquivo)
except FileNotFoundError:
    materias = []

while opcao != "0":
    print("""
    EVOLV
    Become who you're building.

    1 - Estudos
    2 - Projetos
    3 - Diário
    0 - Sair
    """)
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        submenu = ""

        while submenu != "0":
            print("Você selecionou Estudos")
            print("""
        EVOLV / ESTUDOS
        
        1 - Cadastrar matéria
        2 - Listar matérias
        3 - Remover matéria
        0 - Voltar
        """)
            submenu = input("Escolha uma opção: ")

            if submenu == "1":
                materia = input("Qual matéria deseja cadastrar? ")

                if materia == "":
                    print("Digite um nome válido!")

                elif materia in materias:
                    print("Matéria já cadastrada!")

                else:
                    materias.append(materia)
                    with open("materias.json", "w", encoding="utf-8") as arquivo:
                        json.dump(materias, arquivo, ensure_ascii=False, indent=4)
                    print("Matéria cadastrada com sucesso.")
                
            elif submenu == "2":
                if len(materias) == 0:
                    print("Nenhuma matéria foi cadastrada.")
                else:
                    for materia in materias:
                        print(materia)

            elif submenu == "3":
                materia = input("Qual matéria deseja remover? ")
                if materia in materias:
                    print("Matéria removida com sucesso!")
                    materias.remove(materia)
                    with open("materias.json", "w", encoding="utf-8") as arquivo:
                        json.dump(materias, arquivo, ensure_ascii=False, indent=4)
                else:
                    print("Matéria não encontrada.")

    elif opcao == "2":
        print("Você selecionou Projetos")

    elif opcao == "3":
        print("Você selecionou Diário")

    elif opcao == "0":
        print("Você saiu do programa.")

    else:
        print("Opção inválida!")