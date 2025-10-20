import { useEffect, useState } from "react";
import {
  listarMedicos,
  eliminarMedico,
  crearMedico,
  obtenerMedicoPorId,
  actualizarMedico,
} from "../../services";
import type { Medico, MedicoBase } from "../../models";

export const MedicoList = () => {
  const [medicos, setMedicos] = useState<Medico[]>();
  const [editingMedicoId, setEditingMedicoId] = useState<number | null>(null);
  const [showForm, setShowForm] = useState(false);

  // Listar médicos al cargar
  useEffect(() => {
    const getMedicos = async () => {
      try {
        const response = await listarMedicos();
        setMedicos(response);
      } catch (error) {
        console.error("Error al listar médicos", error);
      }
    };
    getMedicos();
  }, []);

  // Eliminar médico
  const handleEliminar = async (id: number) => {
    if (window.confirm("¿Está seguro de eliminar el médico?")) {
      try {
        await eliminarMedico(id);
        setMedicos((prev) => prev?.filter((m) => m.id !== id));
      } catch (error) {
        console.error("Error al eliminar médico", error);
      }
    }
  };

  // Formulario para crear o editar médico
  const MedicoForm = ({ medicoId }: { medicoId?: number }) => {
    const [medicoData, setMedicoData] = useState<MedicoBase>({
      nombre: "",
      apellido: "",
      email: "",
    });

    useEffect(() => {
      if (medicoId) {
        const fetchMedico = async () => {
          try {
            const data = await obtenerMedicoPorId(medicoId);
            setMedicoData({
              nombre: data.nombre,
              apellido: data.apellido,
              email: data.email,
            });
          } catch (error) {
            console.error("Error al obtener médico", error);
          }
        };
        fetchMedico();
      }
    }, [medicoId]);

    const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
      setMedicoData({ ...medicoData, [e.target.name]: e.target.value });
    };

    const handleSubmit = async (e: React.FormEvent) => {
      e.preventDefault();
      try {
        if (medicoId) {
          await actualizarMedico(medicoId, medicoData);
        } else {
          await crearMedico(medicoData);
        }
        const updatedList = await listarMedicos();
        setMedicos(updatedList);
        setShowForm(false);
        setEditingMedicoId(null);
      } catch (error) {
        console.error("Error al guardar médico", error);
      }
    };

    return (
      <form onSubmit={handleSubmit} className="mb-3">
        <input
          name="nombre"
          placeholder="Nombre"
          value={medicoData.nombre}
          onChange={handleChange}
          required
          className="form-control mb-2"
        />
        <input
          name="apellido"
          placeholder="Apellido"
          value={medicoData.apellido}
          onChange={handleChange}
          required
          className="form-control mb-2"
        />
        <input
          name="email"
          placeholder="Email"
          value={medicoData.email}
          onChange={handleChange}
          required
          className="form-control mb-2"
        />
        <button type="submit" className="btn btn-success me-2">
          {medicoId ? "Actualizar" : "Crear"}
        </button>
        <button
          type="button"
          className="btn btn-secondary"
          onClick={() => setShowForm(false)}
        >
          Cancelar
        </button>
      </form>
    );
  };

  return (
    <>
      <button
        className="btn btn-primary mb-3"
        onClick={() => {
          setShowForm(true);
          setEditingMedicoId(null);
        }}
      >
        Nuevo Médico
      </button>

      {showForm && <MedicoForm medicoId={editingMedicoId ?? undefined} />}

      <table className="table table-striped table-hover shadow-sm">
        <thead className="table-primary">
          <tr>
            <th>Id</th>
            <th>Nombre</th>
            <th>Apellido</th>
            <th>Email</th>
            <th className="text-center">Acciones</th>
          </tr>
        </thead>
        <tbody>
          {medicos?.map((medico) => (
            <tr key={medico.id}>
              <td>{medico.id}</td>
              <td>{medico.nombre}</td>
              <td>{medico.apellido}</td>
              <td>{medico.email}</td>
              <td className="text-center">
                <button
                  type="button"
                  className="btn btn-warning me-2"
                  onClick={() => {
                    setEditingMedicoId(medico.id);
                    setShowForm(true);
                  }}
                >
                  Editar
                </button>
                <button
                  type="button"
                  className="btn btn-danger"
                  onClick={() => handleEliminar(medico.id)}
                >
                  Eliminar
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </>
  );
};
