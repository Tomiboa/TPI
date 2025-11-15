from typing import List, Optional
from database import Database
from models.estado import Estado

class SqliteEstadoRepository:
    def __init__(self, db: Database):
        self.db = db

    def obtener_estados(self) -> List[Estado]:
        query = "SELECT id, nombre, descripcion FROM estados"
        rows = self.db.fetch_all(query)
        return [
            Estado(
                id=row["id"],
                nombre=row["nombre"],
                descripcion=row["descripcion"]
            )
            for row in rows
        ]

    def obtener_estado_por_id(self, id: int) -> Optional[Estado]:
        query = "SELECT id, nombre, descripcion FROM estados WHERE id = ?"
        row = self.db.fetch_one(query, (id,))
        if row:
            return Estado(
                id=row["id"],
                nombre=row["nombre"],
                descripcion=row["descripcion"]
            )
        return None

    def crear_estado(self, nombre: str, descripcion: str):
        query = "INSERT INTO estados (nombre, descripcion) VALUES (?, ?)"
        self.db.execute(query, (nombre, descripcion))
        return {"mensaje": "Estado creado"}

    def eliminar_estado(self, id: int) -> bool:
        query = "DELETE FROM estados WHERE id = ?"
        cursor = self.db.execute(query, (id,))
        return cursor.rowcount > 0
