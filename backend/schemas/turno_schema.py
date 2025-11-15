from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# -------------------------------------------------------------------
# Esquema para CREAR un turno
# -------------------------------------------------------------------
class TurnoCreate(BaseModel):
    paciente_id: int
    medico_id: int
    fecha: datetime
    estado_id: int


# -------------------------------------------------------------------
# Esquema para ACTUALIZAR un turno
# -------------------------------------------------------------------
class TurnoUpdate(BaseModel):
    paciente_id: Optional[int] = None
    medico_id: Optional[int] = None
    fecha: Optional[datetime] = None
    estado_id: Optional[int] = None


# -------------------------------------------------------------------
# Sub-esquemas de respuesta
# -------------------------------------------------------------------
class PacienteResponse(BaseModel):
    id: int
    nombre: str
    apellido: str
    email: str

class EspecialidadResponse(BaseModel):
    id: int
    nombre: str
    descripcion: str

class MedicoResponse(BaseModel):
    id: int
    nombre: str
    apellido: str
    email: str
    especialidad: EspecialidadResponse

class EstadoResponse(BaseModel):
    id: int
    nombre: str
    descripcion: str


# -------------------------------------------------------------------
# Esquema para RESPUESTA del turno
# -------------------------------------------------------------------
class TurnoResponse(BaseModel):
    id: int
    fecha: str
    paciente: PacienteResponse
    medico: MedicoResponse
    estado: EstadoResponse

    class Config:
        orm_mode = True
