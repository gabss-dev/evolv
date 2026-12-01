from estudos import cadastrar_materia, listar_materias, remover_materia, cadastrar_tarefa, listar_tarefas, concluir_tarefa, remover_tarefa, editar_tarefa, estatisticas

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
        submenu = ""

        while submenu != "0":
            print("Você selecionou Estudos")
            print("""
        EVOLV / ESTUDOS
        
        1 - Cadastrar matéria
        2 - Listar matérias
        3 - Remover matéria
        4 - Cadastrar tarefa
        5 - Listar tarefas
        6 - Concluir tarefa
        7 - Remover tarefa
        8 - Editar tarefa
        9 - Estatísticas
        0 - Voltar
        """)
            submenu = input("Escolha uma opção: ")
            if submenu == "1":
                cadastrar_materia()
            elif submenu == "2":
                listar_materias()
            elif submenu == "3":
                remover_materia()
            elif submenu == "4":
                cadastrar_tarefa()
            elif submenu == "5":
                listar_tarefas()
            elif submenu == "6":
                concluir_tarefa()
            elif submenu == "7":
                remover_tarefa()
            elif submenu == "8":
                editar_tarefa()
            elif submenu == "9":
                estatisticas()
                
    elif opcao == "2":
        print("Você selecionou Projetos")

    elif opcao == "3":
        print("Você selecionou Diário")

    elif opcao == "0":
        print("Você saiu do programa.")
    else:
        print("Opção inválida!")