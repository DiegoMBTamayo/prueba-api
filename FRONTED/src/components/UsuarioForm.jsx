import React, { useState, useEffect } from "react";

export default function UsuarioForm({ onSubmit, onCancel, usuarioEdit }) {
  const [nombre, setNombre] = useState("");
  const [correo, setCorreo] = useState("");

  // Cargar datos si estamos editando
  useEffect(() => {
    if (usuarioEdit) {
      setNombre(usuarioEdit.nombre);
      setCorreo(usuarioEdit.correo);
    } else {
      setNombre("");
      setCorreo("");
    }
  }, [usuarioEdit]);

  const handleSubmit = (e) => {
    e.preventDefault();

    if (!nombre.trim() || !correo.trim()) {
      alert("Por favor, completa todos los campos.");
      return;
    }

    const usuario = {
      nombre,
      correo,
      fecha_registro:
        usuarioEdit?.fecha_registro ||
        new Date().toISOString().split("T")[0],
    };

    onSubmit(usuario);
  };

  return (
    <div className="modal-overlay">
      <div className="modal-box">
        <h3>{usuarioEdit ? "Editar Usuario" : "Agregar Usuario"}</h3>
        <form onSubmit={handleSubmit} className="form-container">
          <div className="form-group">
            <label>Nombre:</label>
            <input
              type="text"
              value={nombre}
              onChange={(e) => setNombre(e.target.value)}
              placeholder="Ingrese el nombre"
              required
            />
          </div>

          <div className="form-group">
            <label>Correo:</label>
            <input
              type="email"
              value={correo}
              onChange={(e) => setCorreo(e.target.value)}
              placeholder="Ingrese el correo"
              required
            />
          </div>

          <div className="modal-actions">
            <button type="submit" className="btn-confirm">
              {usuarioEdit ? "Guardar Cambios" : "Agregar"}
            </button>
            <button type="button" className="btn-cancel" onClick={onCancel}>
              Cancelar
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}