from database import Database
from models.paciente import Paciente

class SqlitePacienteRepository:
    def __init__(self, db: Database):
        self.db = db

    def crear(self, paciente: Paciente) -> int:
        query = """
        INSERT INTO paciente (nombre, apellido, email)
        VALUES (?, ?, ?, ?)
        """
        params = (paciente.nombre, paciente.apellido, paciente.email)
        return self.db.execute(query, params)

    def obtener_por_id(self, id: int):
        row = self.db.fetchone("SELECT * FROM paciente WHERE id = ?", (id,))
        if row:
            return Paciente(
                id=row["id"],
                nombre=row["nombre"],
                apellido=row["apellido"],
                email=row["email"]
            )
        return None

    def obtener_todos(self):
        rows = self.db.fetchall("SELECT * FROM paciente")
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
        UPDATE paciente SET nombre=?, apellido=?, email=?
        WHERE id=?
        """
        params = (paciente.nombre, paciente.apellido, paciente.email, paciente.id)
        return self.db.execute(query, params) > 0

    def eliminar(self, id: int) -> bool:
        return self.db.execute("DELETE FROM paciente WHERE id = ?", (id,)) > 0
