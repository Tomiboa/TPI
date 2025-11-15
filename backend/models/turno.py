from typing import Optional
from models.paciente import Paciente
from models.medico import Medico
from models.estado import Estado
from datetime import datetime

class Turno:
    def __init__(
        self,
        id: Optional[int],
        paciente: Paciente,
        medico: Medico,
        fecha: datetime,
        estado: Estado
    ):
        self.id = id
        self.paciente = paciente
        self.medico = medico
        self.fecha = fecha
        self.estado = estado
