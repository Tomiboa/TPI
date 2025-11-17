from fastapi import APIRouter, Depends
from database import Database
from controllers.especialidadController import EspecialidadController
from schemas.especialidadSchema import (
    EspecialidadCreate,
    EspecialidadUpdate,
    EspecialidadResponse
)

router = APIRouter(prefix="/especialidades", tags=["Especialidades"])

db = Database()
controller = EspecialidadController(db)

def get_controller():
    return controller

@router.post("/", response_model=EspecialidadResponse)
def crear(data: EspecialidadCreate, ctrl: EspecialidadController = Depends(get_controller)):
    return ctrl.crear(data)

@router.get("/", response_model=list[EspecialidadResponse])
def listar(ctrl: EspecialidadController = Depends(get_controller)):
    return ctrl.obtener_todos()

@router.get("/{id}", response_model=EspecialidadResponse)
def obtener(id: int, ctrl: EspecialidadController = Depends(get_controller)):
    return ctrl.obtener(id)

@router.put("/{id}", response_model=EspecialidadResponse)
def actualizar(id: int, data: EspecialidadUpdate, ctrl: EspecialidadController = Depends(get_controller)):
    return ctrl.actualizar(id, data)

@router.delete("/{id}")
def eliminar(id: int, ctrl: EspecialidadController = Depends(get_controller)):
    ctrl.eliminar(id)
    return {"mensaje": "Especialidad eliminada correctamente"}
