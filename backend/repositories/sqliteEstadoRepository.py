from typing import List, Optional
from database import Database

class SqliteEstadoRepository:
    def __init__(self, db: Database):
        self.db = db

    def obtener_estados(self) -> List[dict]:
        query = "SELECT id, nombre FROM estado"
        estados = self.db.fetch_all(query)
        return [{"id": e[0], "nombre": e[1]} for e in estados]

    def obtener_estado_por_id(self, id: int) -> Optional[dict]:
        query = "SELECT id, nombre FROM estado WHERE id = ?"
        estado = self.db.fetch_one(query, (id,))
        if estado:
            return {"id": estado[0], "nombre": estado[1]}
        return None

    def crear_estado(self, nombre: str) -> dict:
        query = "INSERT INTO estado (nombre) VALUES (?)"
        self.db.execute(query, (nombre,))
        return {"mensaje": "Estado creado"}

    def eliminar_estado(self, id: int) -> bool:
        query = "DELETE FROM estado WHERE id = ?"
        rows = self.db.execute(query, (id,))
        return rows > 0
