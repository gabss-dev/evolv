import sqlite3

def conectar():
    conexao = sqlite3.connect("evolv.db")
    conexao.execute("PRAGMA foreign_keys = ON")
    return conexao

def criar_tabelas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS materias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL UNIQUE
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            materia_id INTEGER NOT NULL,
            descricao TEXT NOT NULL,
            duracao INTEGER NOT NULL,
            concluida INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (materia_id) REFERENCES materias(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS flashcards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            materia_id INTEGER NOT NULL,
            pergunta TEXT NOT NULL,
            resposta TEXT NOT NULL,
            FOREIGN KEY (materia_id) REFERENCES materias(id)
            )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS registros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            humor TEXT NOT NULL,
            texto TEXT NOT NULL,
            data TEXT NOT NULL
            )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projetos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            descricao TEXT NOT NULL,
            tecnologia TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Planejado',
            progresso INTEGER NOT NULL DEFAULT 0,
            CHECK (progresso BETWEEN 0 AND 100)
        )
    """)

    conexao.commit()
    conexao.close()