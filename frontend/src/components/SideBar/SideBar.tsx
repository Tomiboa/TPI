import { Link } from 'react-router-dom';
import './Sidebar.css'

import "bootstrap/dist/css/bootstrap.min.css";
import 'bootstrap/dist/js/bootstrap.bundle.min';

export const SideBar = () =>  {
    return(
    <>
    <div className="sidebar">
        <h1 className="sidebar-title">Menú</h1>
        <ul className="nav flex-column">

            <li className='nav-item'>
                <Link to="/" className='nav-link'>
                    Inicio
                </Link>
            </li>

            {/* MÉDICOS */}
            <li className='nav-item'>
                <Link to="/nuevo-medico" className='nav-link'>
                    Nuevo Médico
                </Link>
            </li>
            <li className='nav-item'>
                <Link to="/medicos" className='nav-link'>
                    Listado de médicos
                </Link>
            </li>

            {/* ESPECIALIDADES */}
            <li className='nav-item'>
                <Link to="/especialidades" className='nav-link'>
                    Listado de especialidades
                </Link>
            </li>
            <li className='nav-item'>
                <Link to="/nueva-especialidad" className='nav-link'>
                    Nueva especialidad
                </Link>
            </li>

            {/* TURNOS */}
            <li className='nav-item'>
                <Link to="/turnos" className='nav-link'>
                    Turnos
                </Link>
            </li>

        </ul>
    </div>  
    </>
)
}

export default SideBar;
