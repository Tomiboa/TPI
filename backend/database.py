import sqlite3

class Database:
    def __init__(self, db_name="medicos.db"):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        # Tabla ESTADO
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS estado (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL
            );
        """)

        # Tabla PACIENTE
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS paciente (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                email TEXT NOT NULL
            );
        """)

        # Tabla ESPECIALIDAD
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS especialidad (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT
            );
        """)

        # Tabla MEDICO
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS medico (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                email TEXT NOT NULL,
                especialidad_id INTEGER,
                FOREIGN KEY (especialidad_id) REFERENCES especialidad(id)
            );
        """)

        # Tabla TURNOS (la que vos ya tenías)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS turnos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente TEXT NOT NULL,
                medico TEXT NOT NULL,
                fecha TEXT NOT NULL
            );
        """)

        # Tabla TURNO REAL usada por tus repositorios
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS turno (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER NOT NULL,
                medico_id INTEGER NOT NULL,
                fecha TEXT NOT NULL,
                estado_id INTEGER NOT NULL,
                FOREIGN KEY (paciente_id) REFERENCES paciente(id),
                FOREIGN KEY (medico_id) REFERENCES medico(id),
                FOREIGN KEY (estado_id) REFERENCES estado(id)
            );
        """)

        self.conn.commit()

    # INSERT / UPDATE / DELETE
    def execute(self, query, params=()):
        self.cursor.execute(query, params)
        self.conn.commit()
        return self.cursor

    # SELECT 1 ROW
    def fetch_one(self, query, params=()):
        self.cursor.execute(query, params)
        return self.cursor.fetchone()

    # SELECT MANY ROWS
    def fetch_all(self, query, params=()):
        self.cursor.execute(query, params)
        return self.cursor.fetchall()
