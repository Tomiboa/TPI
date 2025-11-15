from fastapi import APIRouter, Depends, HTTPException
from schemas.turno_schema import TurnoCreate, TurnoUpdate, TurnoResponse
from controllers.turno.turno_controller import TurnoController
from database import Database

router = APIRouter(prefix="/turnos", tags=["Turnos"])

# Crear instancia única
db = Database()
turno_controller = TurnoController(db)

def get_controller():
    return turno_controller


@router.post("/", response_model=TurnoResponse)
def crear_turno(turno: TurnoCreate, controller: TurnoController = Depends(get_controller)):
    return controller.crear_turno(turno)


@router.get("/", response_model=list[TurnoResponse])
def listar(controller: TurnoController = Depends(get_controller)):
    return controller.obtener_turnos()


@router.get("/{id}", response_model=TurnoResponse)
def obtener(id: int, controller: TurnoController = Depends(get_controller)):
    turno = controller.obtener_turno(id)
    if turno is None:
        raise HTTPException(status_code=404, detail="Turno no encontrado")
    return turno


@router.put("/{id}", response_model=TurnoResponse)
def actualizar(id: int, data: TurnoUpdate, controller: TurnoController = Depends(get_controller)):
    turno = controller.obtener_turno(id)
    if turno is None:
        raise HTTPException(status_code=404, detail="Turno no encontrado")

    return controller.actualizar_turno(id, data)


@router.delete("/{id}")
def eliminar(id: int, controller: TurnoController = Depends(get_controller)):
    turno = controller.obtener_turno(id)
    if turno is None:
        raise HTTPException(status_code=404, detail="Turno no encontrado")

    controller.eliminar_turno(id)
    return {"mensaje": "Turno eliminado correctamente"}
