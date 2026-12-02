from estudos import cadastrar_materia, listar_materias, remover_materia
from estudos import cadastrar_tarefa, listar_tarefas, concluir_tarefa, remover_tarefa, editar_tarefa
from flashcards import cadastrar_flashcard, listar_flashcards, revisar_flashcards, remover_flashcard, editar_flashcard
from estudos import estatisticas
from projetos import cadastrar_projeto, listar_projetos, atualizar_progresso, editar_projeto, remover_projeto, filtrar_projetos
from diario import cadastrar_registro, listar_registros, buscar_registros, editar_registro, remover_registro

def menu_materias():
    opcao = ""
    while opcao != "0":
        print("""
        EVOLV / MATÉRIAS

        1 - Cadastrar matéria
        2 - Listar matérias
        3 - Remover matéria
        0 - Voltar
        """)
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cadastrar_materia()
        elif opcao == "2":
            listar_materias()
        elif opcao == "3":
            remover_materia()
        elif opcao != "0":
            print("Opção inválida!")

def menu_tarefas():
    opcao = ""
    while opcao != "0":
        print("""
        EVOLV / TAREFAS

        1 - Cadastrar tarefa
        2 - Listar tarefas
        3 - Concluir tarefa
        4 - Remover tarefa
        5 - Editar tarefa
        0 - Voltar
        """)
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cadastrar_tarefa()
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            concluir_tarefa()
        elif opcao == "4":
            remover_tarefa()
        elif opcao == "5":
            editar_tarefa()
        elif opcao != "0":
            print("Opção inválida!")

def menu_flashcards():
    opcao = ""
    while opcao != "0":
        print("""
        EVOLV / FLASHCARDS

        1 - Cadastrar flashcard
        2 - Listar flashcards
        3 - Revisar flashcards
        4 - Remover flashcard
        5 - Editar flashcard
        0 - Voltar
        """)
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cadastrar_flashcard()
        elif opcao == "2":
            listar_flashcards()
        elif opcao == "3":
            revisar_flashcards()
        elif opcao == "4":
            remover_flashcard()
        elif opcao == "5":
            editar_flashcard()
        elif opcao != "0":
            print("Opção inválida!")

def menu_estudos():
    opcao = ""
    while opcao != "0":
        print("""
        EVOLV / STUDYHUB

        1 - Matérias
        2 - Tarefas
        3 - Flashcards
        4 - Estatísticas
        0 - Voltar
        """)
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_materias()
        elif opcao == "2":
            menu_tarefas()
        elif opcao == "3":
            menu_flashcards()
        elif opcao == "4":
            estatisticas()
        elif opcao != "0":
            print("Opção inválida!")

def menu_projetos():
    opcao = ""
    while opcao != "0":
        print("""
        EVOLV / DEVTRACK

        1 - Cadastrar projeto
        2 - Listar projetos
        3 - Atualizar progresso
        4 - Editar projeto
        5 - Remover projeto
        6 - Filtrar projetos
        0 - Voltar
        """)
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cadastrar_projeto()
        elif opcao == "2":
            listar_projetos()
        elif opcao == "3":
            atualizar_progresso()
        elif opcao == "4":
            editar_projeto()
        elif opcao == "5":
            remover_projeto()
        elif opcao == "6":
            filtrar_projetos()
        elif opcao != "0":
            print("Opção inválida!")

def menu_diario():
    opcao = ""
    while opcao != "0":
        print("""
        EVOLV / LIFELOG

        1 - Cadastrar registro
        2 - Listar registros
        3 - Buscar registros por data
        4 - Editar registro
        5 - Remover registro
        0 - Voltar
        """)
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            cadastrar_registro()
        elif opcao == "2":
            listar_registros()
        elif opcao == "3":
            buscar_registros()
        elif opcao == "4":
            editar_registro()
        elif opcao == "5":
            remover_registro()
        elif opcao != "0":
            print("Opção inválida!")