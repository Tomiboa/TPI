from models.especialidad import Especialidad
from schemas.especialidadSchema import EspecialidadCreate, EspecialidadUpdate
from repositories.sqliteEspecialidadRepository import SqliteEspecialidadRepository

class EspecialidadController:
    def __init__(self, db):
        self.repo = SqliteEspecialidadRepository(db)

    def crear(self, data: EspecialidadCreate):
        esp = Especialidad(None, data.nombre, data.descripcion)
        self.repo.save(esp)
        return esp 


    def obtener_todos(self):
        return self.repo.getAll()

    def obtener(self, id: int):
        return self.repo.getById(id)

    def actualizar(self, id: int, data: EspecialidadUpdate):
        esp = self.repo.getById(id)
        if not esp:
            return None
        esp.nombre = data.nombre
        esp.descripcion = data.descripcion
        self.repo.update(esp)
        return esp

    def eliminar(self, id: int):
        return self.repo.deleteById(id)
