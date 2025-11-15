from repositories.sqliteTurnoRepository import SqliteTurnoRepository
from repositories.sqliteMedicoRepository import SqliteMedicoRepository
from repositories.sqlitePacienteRepository import SqlitePacienteRepository
from repositories.sqliteEstadoRepository import SqliteEstadoRepository
from models.turno import Turno

class TurnoController:

    def __init__(self, db):
        self.repo = SqliteTurnoRepository(db)
        self.repos_medicos = SqliteMedicoRepository(db)
        self.repos_pacientes = SqlitePacienteRepository(db)
        self.repos_estados = SqliteEstadoRepository(db)

    def crear_turno(self, data):
        paciente = self.repos_pacientes.obtener_por_id(data.paciente_id)
        medico = self.repos_medicos.getById(data.medico_id)
        estado = self.repos_estados.obtener_estado_por_id(data.estado_id)

        nuevo_turno = Turno(
            id=None,
            paciente=paciente,
            medico=medico,
            fecha=data.fecha,
            estado=estado
        )

        # Obtener ID autogenerado
        new_id = self.repo.save(nuevo_turno)
        nuevo_turno.id = new_id

        # Convertir fecha a string si el schema lo necesita
        nuevo_turno.fecha = nuevo_turno.fecha.isoformat()

        return nuevo_turno


    def obtener_turnos(self):
        return self.repo.getAll()

    def obtener_turno(self, id):
        return self.repo.getById(id)

    def actualizar_turno(self, id, data):
        turno = self.repo.getById(id)

        if data.paciente_id:
            turno.paciente = self.repos_pacientes.obtener_por_id(data.paciente_id)
        if data.medico_id:
            turno.medico = self.repos_medicos.getById(data.medico_id)
        if data.fecha:
            turno.fecha = data.fecha
        if data.estado_id:
            turno.estado = self.repos_estados.obtener_estado_por_id(data.estado_id)

        self.repo.update(turno)
        return turno

    def eliminar_turno(self, id):
        return self.repo.deleteById(id)
