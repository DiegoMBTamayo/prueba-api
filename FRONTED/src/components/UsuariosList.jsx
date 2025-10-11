import React from "react";

export default function UsuariosList({ usuarios, onDelete, onEdit }) {
  return (
    <div className="table-container">
      <h2>Lista de Usuarios</h2>
      <p className="user-count">Total: {usuarios.length}</p>
      <table className="user-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Nombre</th>
            <th>Correo</th>
            <th>Fecha de Registro</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          {usuarios.map((u) => (
            <tr key={u.id}>
              <td>{u.id}</td>
              <td>{u.nombre}</td>
              <td>{u.correo}</td>
              <td>{u.fecha_registro}</td>
              <td>
                <button className="btn-edit" onClick={() => onEdit(u)}>
                  Editar
                </button>
                <button
                  className="btn-delete"
                  onClick={() => onDelete(u.id)} // 🔹 Solo avisa al padre
                >
                  Eliminar
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}