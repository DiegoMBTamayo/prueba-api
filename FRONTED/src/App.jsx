import React, { useState, useEffect } from "react";
import axios from "axios";
import UsuariosList from "./components/UsuariosList";
import UsuarioForm from "./components/UsuarioForm";
import "./App.css";

function App() {
  const [usuarios, setUsuarios] = useState([]);
  const [showForm, setShowForm] = useState(false);
  const [usuarioEdit, setUsuarioEdit] = useState(null);
  const [usuarioAEliminar, setUsuarioAEliminar] = useState(null);

  const API_URL = "http://127.0.0.1:5000/usuarios";

  // Cargar usuarios desde la base de datos
  useEffect(() => {
    fetchUsuarios();
  }, []);

  const fetchUsuarios = async () => {
    try {
      const res = await axios.get(API_URL);
      setUsuarios(res.data);
    } catch (error) {
      console.error("Error al obtener usuarios:", error);
    }
  };

  // Agregar o editar usuario
  const handleAddUser = async (nuevoUsuario) => {
    try {
      if (usuarioEdit) {
        // Si hay usuario en edición → actualiza
        await axios.put(`${API_URL}/${usuarioEdit.id}`, nuevoUsuario);
      } else {
        // Si no hay usuario → crea nuevo
        await axios.post(API_URL, nuevoUsuario);
      }
      fetchUsuarios();
      setShowForm(false);
      setUsuarioEdit(null);
    } catch (error) {
      console.error("Error al guardar usuario:", error);
    }
  };

  // Editar usuario
  const handleEditUser = (usuario) => {
    setUsuarioEdit(usuario);
    setShowForm(true);
  };

  // Confirmar eliminación
  const confirmarEliminacion = async () => {
    try {
      await axios.delete(`${API_URL}/${usuarioAEliminar}`);
      fetchUsuarios();
      setUsuarioAEliminar(null);
    } catch (error) {
      console.error("Error al eliminar usuario:", error);
    }
  };

  return (
    <div className="app-container">
      <div className="header">
        <h1>Gestión de Usuarios</h1>
        <p className="grupo-texto">Grupo 6</p>
      </div>

      <div className="actions-top">
        <button
          onClick={() => {
            setUsuarioEdit(null);
            setShowForm(true);
          }}
          className="btn-confirm"
        >
          + Nuevo Usuario
        </button>
      </div>

      <UsuariosList
        usuarios={usuarios}
        onEdit={handleEditUser}
        onDelete={(id) => setUsuarioAEliminar(id)}
      />

      {/* Modal del formulario */}
      {showForm && (
        <UsuarioForm
          onSubmit={handleAddUser}
          onCancel={() => {
            setShowForm(false);
            setUsuarioEdit(null);
          }}
          usuarioEdit={usuarioEdit}
        />
      )}

      {/* Modal de confirmación de eliminación */}
      {usuarioAEliminar && (
        <div className="modal-overlay">
          <div className="modal-box">
            <h3>Confirmar Eliminación</h3>
            <p>¿Estás seguro de eliminar este usuario?</p>
            <div className="modal-actions">
              <button onClick={confirmarEliminacion} className="btn-confirm">
                Sí, eliminar
              </button>
              <button
                onClick={() => setUsuarioAEliminar(null)}
                className="btn-cancel"
              >
                Cancelar
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default App