from database import Database
from models.especialidad import Especialidad

class SqliteEspecialidadRepository:
    def __init__(self, db: Database):
        self.db = db

    def save(self, especialidad):
        query = """
            INSERT INTO especialidades (nombre, descripcion)
            VALUES (?, ?)
        """
        cursor = self.db.execute(query, (especialidad.nombre, especialidad.descripcion))
        especialidad.id = cursor.lastrowid  # ← ASIGNAR EL ID
        return especialidad.id

    def getAll(self):
        query = "SELECT * FROM especialidades"
        rows = self.db.fetch_all(query)
        return [
            Especialidad(
                id=row["id"],
                nombre=row["nombre"],
                descripcion=row["descripcion"]
            )
            for row in rows
        ]

    def getById(self, id):
        row = self.db.fetch_one("SELECT * FROM especialidades WHERE id = ?", (id,))
        if row:
            return Especialidad(row["id"], row["nombre"], row["descripcion"])
        return None

    def update(self, especialidad):
        query = """
            UPDATE especialidades SET nombre=?, descripcion=?
            WHERE id=?
        """
        self.db.execute(query, (especialidad.nombre, especialidad.descripcion, especialidad.id))

    def deleteById(self, id):
        cursor = self.db.execute("DELETE FROM especialidades WHERE id = ?", (id,))
        return cursor.rowcount > 0
