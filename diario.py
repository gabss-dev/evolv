import json
from datetime import datetime

def carregar_diario():
    try:
        with open("diario.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []
    
def salvar_diario():
    with open("diario.json", "w", encoding="utf-8") as arquivo:
        json.dump(registros, arquivo, ensure_ascii=False, indent=4)

def cadastrar_registro():
    titulo = input("Título do registro: ")
    humor = input("Como você está se sentindo hoje? ")
    texto = input("Escreva sobre o seu dia: ")
    if titulo == "" or humor == "" or texto == "":
        print("Preencha todos os campos!")
        return
    data = datetime.now().strftime("%d/%m/%Y %H:%M")
    registro = {
        "titulo": titulo,
        "humor": humor,
        "texto": texto,
        "data": data
        }
    registros.append(registro)
    salvar_diario()
    print("Registro cadastrado com sucesso!")

def listar_registros():
    if len(registros) == 0:
        print("Nenhum registro cadastrado.")
        return
    for registro in registros:
        print("Data: ", registro["data"])
        print("Título: ", registro["titulo"])
        print("Humor: ", registro["humor"])
        print("Diário:", registro["texto"])

def buscar_registros():
    data = input("Digite a data (DD/MM/AAAA): ")
    try:
        datetime.strptime(data, "%d/%m/%Y")
    except ValueError:
        print("Data inválida! Utilize o formato DD/MM/AAAA.")
        return
    encontrado = False
    for registro in registros:
        if registro["data"].startswith(data):
            print("Título:", registro["titulo"])
            print("Humor:", registro["humor"])
            print("Diário:", registro["texto"])
            encontrado = True
    if encontrado == False:
        print("Nenhum registro encontrado nessa data.")

def editar_registro():
    if len(registros) == 0:
        print("Nenhum registro cadastrado.")
        return
    for indice, registro in enumerate(registros, start=1):
        print(indice, "-", registro["titulo"])
    try:
        numero = int(input("Qual registro deseja editar? "))
    except ValueError:
        print("Digite um número válido!")
        return
    if numero < 1 or numero > len(registros):
        print("Registro não encontrado.")
        return
    registro = registros[numero - 1]
    titulo = input("Novo título: ")
    humor = input("Novo humor: ")
    texto = input("Novo texto: ")
    if titulo == "" or humor == "" or texto == "":
        print("Preencha todos os campos!")
        return
    registro["titulo"] = titulo
    registro["humor"] = humor
    registro["texto"]  = texto
    salvar_diario() 
    print("Registro editado com sucesso!")

def remover_registro():
    if len(registros) == 0:
        print("Nenhum registro cadastrado.")
        return
    for indice, registro in enumerate(registros, start=1):
        print(indice, "-", registro["titulo"])
    try:
        numero = int(input("Qual registro deseja remover? "))
    except ValueError:
        print("Digite um número válido!")
        return
    if numero < 1 or numero > len(registros):
        print("Registro não encontrado.")
        return
    registros.pop(numero - 1)
    salvar_diario()
    print("Registro removido com sucesso!")

registros = carregar_diario()