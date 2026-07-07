import sqlite3

class BD:

    def __init__(self):
        self.conexao = sqlite3.connect("banco.db")
        cursor = self.conexao.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS bodybuilder(id INTEGER PRIMARY KEY, nome, carga, serie, repeticao, dificuldade)")
        self.conexao.commit()
        cursor.close()

    def inserir(self, nome, carga, serie, repeticao, dificuldade):
        cursor = self.conexao.cursor()
        cursor.execute("INSERT INTO bodybuilder(nome, carga, serie, repeticao, dificuldade) VALUES (?,?,?,?,?)",(nome, carga, serie, repeticao, dificuldade))
        
        if (cursor.rowcount > 0):
            id = cursor.lastrowid
        else:
            id = None

        self.conexao.commit()
        cursor.close()
        return id
    
    def buscar(self, id):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM bodybuilder WHERE id = ?", str(id))
        retorno = cursor.fetchone()
        cursor.close()
        return retorno