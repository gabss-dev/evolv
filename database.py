import sqlite3

conexao = sqlite3.connect("evolv.db")
cursor = conexao.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS materias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE
    )
""")
cursor.execute("INSERT INTO materias (nome) VALUES (?)", ("Python",))
cursor.execute("INSERT INTO materias (nome) VALUES (?)", ("SQL",))
conexao.commit()
conexao.close()
print("Banco de dados configurado com sucesso!")