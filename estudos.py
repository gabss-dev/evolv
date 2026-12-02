import json
def salvar_materias():
    with open("materias.json", "w", encoding="utf-8") as arquivo:
        json.dump(materias, arquivo, ensure_ascii=False, indent=4)

def salvar_tarefas():
    with open("tarefas.json", "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, ensure_ascii=False, indent=4)

def carregar_materias():
    try:
        with open("materias.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []

def carregar_tarefas():
    try:
        with open("tarefas.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return[]

def cadastrar_materia():
    materia = input("Qual matéria deseja cadastrar? ")
    if materia == "":
        print("Digite um nome válido!")
    elif materia in materias:
        print("Matéria já cadastrada!")
    else:
        materias.append(materia)
        salvar_materias()
        print("Matéria cadastrada com sucesso.")

def listar_materias():
    if len(materias) == 0:
        print("Nenhuma matéria foi cadastrada.")
    else:
        for materia in materias:
            print(materia)

def remover_materia():
    from flashcards import flashcards
    materia = input("Qual matéria deseja remover? ")
    if materia in materias:
        for tarefa in tarefas:
            if tarefa["materia"] == materia:
                print("Essa matéria possui tarefas vinculadas.")
                return
        for flashcard in flashcards:
            if flashcard["materia"] == materia:
                print("Essa matéria possui flashcards vinculados.")
                return

        materias.remove(materia)
        salvar_materias()
        print("Matéria removida com sucesso.")
    else:
        print("Matéria não encontrada.")

def cadastrar_tarefa():
    listar_materias()
    materia = input("Qual a matéria? ")
    if materia not in materias:
        print("Matéria não cadastrada!")
        return
    descricao = input("O que deseja estudar? ")
    if descricao == "":
        print("Digite uma descrição válida!")
        return
    try:
        duracao = int(input("Duração em minutos: "))
    except ValueError:
        print("Digite uma duração válida!")
        return
    
    if duracao <= 0:
        print("Digite uma duração válida!")
        return

    tarefa = {
            "materia": materia,
            "descricao": descricao,
            "duracao": duracao,
            "concluida": False
        }
    tarefas.append(tarefa)
    salvar_tarefas()
    print("Tarefa cadastrada com sucesso!")

def listar_tarefas():
    if len(tarefas) == 0:
        print("Nenhuma tarefa cadastrada.")
    else:
        for tarefa in tarefas:
            if tarefa["concluida"] == True:
                status = "Concluída"
            else:
                status = "Pendente"
            print(tarefa["materia"], tarefa["duracao"], tarefa["descricao"], status)

def concluir_tarefa():
    if len(tarefas) == 0:
        print("Nenhuma tarefa cadastrada.")
        return
    for indice, tarefa in enumerate(tarefas, start=1):
        print(indice, "-", tarefa["descricao"])
    try:
        numero = int(input("Qual tarefa deseja concluir? "))
    except ValueError:
        print("Digite um número válido!")
        return
    if numero < 1 or numero > len(tarefas):
        print("Tarefa não encontrada.")
        return
    tarefas[numero - 1]["concluida"] = True
    salvar_tarefas()
    print("Tarefa concluída com sucesso.")

def remover_tarefa():
    if len(tarefas) == 0:
        print("Nenhuma tarefa cadastrada.")
        return
    for indice, tarefa in enumerate(tarefas, start=1):
        print(indice, "-", tarefa["descricao"])
    try:
        numero = int(input("Qual tarefa deseja remover?"))
    except ValueError:
        print("Digite um número válido!")
        return
    if numero < 1 or numero > len(tarefas):
        print("Tarefa não encontrada.")
        return
    tarefas.pop(numero-1)
    salvar_tarefas()
    print("Tarefa removida com sucesso.")

def editar_tarefa():
    if len(tarefas) == 0:
        print("Nenhuma tarefa cadastrada.")
        return
    for indice, tarefa in enumerate(tarefas, start=1):
        print(indice, "-", tarefa["descricao"])
    try:
        numero = int(input("Qual tarefa deseja editar? "))
    except ValueError:
        print("Digite um número válido!")
        return
    if numero < 1 or numero > len(tarefas):
        print("Tarefa não encontrada.")
        return
    tarefa = tarefas[numero - 1]
    descricao = input("Nova descrição: ")
    if descricao == "":
            print("Digite uma descrição válida!")
            return
    try:
        duracao = int(input("Nova duração em minutos: "))
    except ValueError:
        print("Digite um número válido!")
        return
    if duracao <= 0:
        print("Digite uma duração válida!")
        return
    tarefa["descricao"] = descricao
    tarefa["duracao"] = duracao
    salvar_tarefas()
    print("Tarefa atualizada com sucesso.")

def estatisticas():
    total_materias = len(materias)
    total_tarefas = len(tarefas)
    concluidas = 0
    tempo_total = 0
    for tarefa in tarefas:
        if tarefa["concluida"] == True:
            concluidas = concluidas + 1
            tempo_total = tempo_total + tarefa["duracao"]
    pendentes = total_tarefas - concluidas
    if total_tarefas > 0:
        taxa_conclusao = (concluidas / total_tarefas) * 100
    else:
        taxa_conclusao = 0
    print("Total de matérias: ", total_materias)
    print("Total de tarefas: ", total_tarefas)
    print("Tarefas concluídas: ", concluidas)
    print("Tarefas pendentes: ", pendentes)
    print("Tempo estudado: ", tempo_total, "minutos")
    print("Taxa de conclusão: ", taxa_conclusao, "%")
materias = carregar_materias()
tarefas = carregar_tarefas()