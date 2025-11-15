from interfaces.interfacePersistencia import IRepository
from database import Database

from models.turno import Turno
from models.paciente import Paciente
from models.medico import Medico
from models.estado import Estado
from models.especialidad import Especialidad


class SqliteTurnoRepository(IRepository):

    def __init__(self, db: Database):
        self.db = db

    def save(self, turno: Turno):
        query = """
            INSERT INTO turnos (paciente_id, medico_id, fecha, estado_id)
            VALUES (?, ?, ?, ?)
        """
        cursor = self.db.execute(query, (
            turno.paciente.id,
            turno.medico.id,
            turno.fecha,
            turno.estado.id
        ))
        return cursor.lastrowid


    def getAll(self):
        query = """
            SELECT 
                t.id, t.fecha,

                -- Paciente
                p.id, p.nombre, p.apellido, p.email,

                -- Médico
                m.id, m.nombre, m.apellido, m.email,
                e.id, e.nombre, e.descripcion,

                -- Estado
                es.id, es.nombre, es.descripcion

            FROM turnos t
            JOIN pacientes p ON t.paciente_id = p.id
            JOIN medicos m ON t.medico_id = m.id
            JOIN especialidades e ON m.especialidad_id = e.id
            JOIN estados es ON t.estado_id = es.id
        """

        cursor = self.db.execute(query)
        filas = cursor.fetchall()

        turnos = []

        for f in filas:
            paciente = Paciente(f[2], f[3], f[4], f[5])

            especialidad = Especialidad(f[10], f[11], f[12])

            medico = Medico(f[6], f[7], f[8], f[9], especialidad)

            estado = Estado(f[13], f[14], f[15])

            turno = Turno(
                id=f[0],
                fecha=f[1],
                paciente=paciente,
                medico=medico,
                estado=estado
            )

            turnos.append(turno)


        return turnos

    def getById(self, id):
        query = """
            SELECT 
                t.id, t.fecha,

                p.id, p.nombre, p.apellido, p.email,
                m.id, m.nombre, m.apellido, m.email,
                e.id, e.nombre, e.descripcion,
                es.id, es.nombre, es.descripcion

            FROM turnos t
            JOIN pacientes p ON t.paciente_id = p.id
            JOIN medicos m ON t.medico_id = m.id
            JOIN especialidades e ON m.especialidad_id = e.id
            JOIN estados es ON t.estado_id = es.id
            WHERE t.id = ?
        """

        cursor = self.db.execute(query, (id,))
        f = cursor.fetchone()
        if not f:
            return None

        paciente = Paciente(f[2], f[3], f[4], f[5])

        especialidad = Especialidad(f[10], f[11], f[12])

        medico = Medico(f[6], f[7], f[8], f[9], especialidad)

        estado = Estado(f[13], f[14], f[15])


        return Turno(f[0], paciente, medico, f[1], estado)

    def update(self, turno: Turno):
        query = """
            UPDATE turnos
            SET paciente_id = ?, medico_id = ?, fecha = ?, estado_id = ?
            WHERE id = ?
        """
        self.db.execute(query, (
            turno.paciente.id,
            turno.medico.id,
            turno.fecha,
            turno.estado.id,
            turno.id
        ))

    def deleteById(self, id):
        query = "DELETE FROM turnos WHERE id = ?"
        cursor = self.db.execute(query, (id,))
        return cursor.rowcount > 0
