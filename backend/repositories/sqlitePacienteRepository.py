from database import Database
from models.paciente import Paciente

class SqlitePacienteRepository:
    def __init__(self, db: Database):
        self.db = db

    def crear(self, paciente: Paciente) -> int:
        query = """
        INSERT INTO pacientes (nombre, apellido, email)
        VALUES (?, ?, ?)
        """
        params = (paciente.nombre, paciente.apellido, paciente.email)
        self.db.execute(query, params)
        return self.db.cursor.lastrowid

    def obtener_por_id(self, id: int):
        row = self.db.fetch_one("SELECT * FROM pacientes WHERE id = ?", (id,))
        if row:
            return Paciente(
                id=row["id"],
                nombre=row["nombre"],
                apellido=row["apellido"],
                email=row["email"]
            )
        return None

    def obtener_todos(self):
        rows = self.db.fetch_all("SELECT * FROM pacientes")
        return [
            Paciente(
                id=row["id"],
                nombre=row["nombre"],
                apellido=row["apellido"],
                email=row["email"]
            )
            for row in rows
        ]

    def actualizar(self, paciente: Paciente) -> bool:
        query = """
        UPDATE pacientes SET nombre=?, apellido=?, email=?
        WHERE id=?
        """
        params = (paciente.nombre, paciente.apellido, paciente.email, paciente.id)
        result = self.db.execute(query, params)
        return result.rowcount > 0

    def eliminar(self, id: int) -> bool:
        result = self.db.execute("DELETE FROM pacientes WHERE id = ?", (id,))
        return result.rowcount > 0

