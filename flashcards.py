import json
from estudos import materias, listar_materias

def carregar_flashcards():
    try:
        with open("flashcards.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []

def salvar_flashcards():
    with open("flashcards.json", "w", encoding="utf-8") as arquivo:
        json.dump(flashcards, arquivo, ensure_ascii=False, indent=4)

def cadastrar_flashcard():
    listar_materias()
    materia = input("Qual matéria deseja estudar? ")
    if materia not in materias:
        print("Matéria não encontrada.")
        return
    pergunta = input("Digite a pergunta: ")
    resposta = input("Digite a resposta: ")
    if pergunta.strip() == "" or resposta.strip() == "":
        print("Preencha todos os campos!")
        return
    flashcard = {
        "materia": materia,
        "pergunta": pergunta,
        "resposta": resposta
    }

    flashcards.append(flashcard)
    salvar_flashcards()
    print("Flashcard cadastrado com sucesso.")

def listar_flashcards():
    if len(flashcards) == 0:
        print("Nenhum flashcard cadastrado.")
        return
    for flashcard in flashcards:
        print("Matéria:", flashcard["materia"])

def revisar_flashcards():
    if len(flashcards) == 0:
        print("Nenhum flashcard cadastrado.")
        return
    for flashcard in flashcards:
        print("Matéria:", flashcard["materia"])
        print("Pergunta:", flashcard["pergunta"])
        input("Pressione Enter para revelar a resposta...")
        print("Resposta:", flashcard["resposta"])
        print("--------------------")

def remover_flashcard():
    if len(flashcards) == 0:
        print("Nenhum flashcard cadastrado.")
        return
    for indice, flashcard in enumerate(flashcards, start=1):
        print(indice, "-", flashcard["pergunta"])
    try:
        numero = int(input("Qual flashcard deseja remover? "))
    except ValueError:
        print("Digite um número válido!")
        return
    if numero < 1 or numero > len(flashcards):
        print("Flashcard não encontrado.")
        return
    flashcards.pop(numero-1)
    salvar_flashcards()
    print("Flashcard removido com sucesso.")

def editar_flashcard():
    if len(flashcards) == 0:
        print("Nenhum flashcard cadastrado.")
        return
    for indice, flashcard in enumerate(flashcards, start=1):
        print(indice, "-", flashcard["pergunta"])
    try:
        numero = int(input("Qual flashcard deseja editar? "))
    except ValueError:
        print("Digite um número válido!")
        return
    if numero < 1 or numero > len(flashcards):
        print("Flashcard não encontrado.")
        return
    flashcard = flashcards[numero - 1]
    pergunta = input("Nova pergunta: ")
    resposta = input("Nova resposta: ")
    if pergunta.strip() == "" or resposta.strip() == "":
            print("Preencha todos os campos!")
            return
    flashcard["pergunta"] = pergunta
    flashcard["resposta"] = resposta
    salvar_flashcards()
    print("Flashcard editado com sucesso.")

flashcards = carregar_flashcards()