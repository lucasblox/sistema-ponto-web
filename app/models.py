def criar_tabela(db):
    db.execute("""
        CREATE TABLE IF NOT EXISTS funcionarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            cpf TEXT,
            nascimento TEXT,
            mes TEXT,
            arquivo TEXT
        )
    """)
    db.commit()
