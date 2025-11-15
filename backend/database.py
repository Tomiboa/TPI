import sqlite3

class Database:
    def __init__(self, db_name="medicos.db"):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row  # para obtener diccionarios
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        # ... (todo tu código de creación de tablas)
        self.conn.commit()

    # Ejecuta INSERT / UPDATE / DELETE
    def execute(self, query, params=()):
        self.cursor.execute(query, params)
        self.conn.commit()
        return self.cursor

    # Obtener un solo registro
    def fetch_one(self, query, params=()):
        self.cursor.execute(query, params)
        return self.cursor.fetchone()

    # Obtener varios registros
    def fetch_all(self, query, params=()):
        self.cursor.execute(query, params)
        return self.cursor.fetchall()
