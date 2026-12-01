from menus import menu_estudos

opcao = ""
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
        menu_estudos()
    elif opcao == "2":
        print("Você selecionou Projetos")
    elif opcao == "3":
        print("Você selecionou Diário")
    elif opcao == "0":
        print("Você saiu do programa.")
    else:
        print("Opção inválida!")