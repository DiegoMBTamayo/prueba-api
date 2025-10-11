from flask import Flask, jsonify, request
import mysql.connector
from datetime import date
from config import Config # Importa la configuración desde config.py
from flask_cors import CORS
from decimal import Decimal

app = Flask(__name__, static_folder="static", template_folder="templates")
CORS(app)

@app.route('/')
def home():
    return jsonify({"mensaje": "Bienvenido a la API Flask"})


def get_db_connection():
    """Intenta establecer y devolver una conexión a la DB."""
    try:
        conn = mysql.connector.connect(**Config.DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        print(f"Error al conectar a MySQL: {err}")
        return None
    
def jsonify_user(user):
    """Convierte el objeto usuario (incluyendo la fecha) a un formato JSON serializable."""
    if isinstance(user, dict):
        if 'fecha_registro' in user and isinstance(user['fecha_registro'], date):
            user['fecha_registro'] = user['fecha_registro'].isoformat()
    return user

# ----------------------------------------------------------------------
# ENDPOINTS 
# ----------------------------------------------------------------------

# 1. GET (Obtener todos los usuarios)
@app.route('/usuarios', methods=['GET'])
def get_usuarios():
    """Lista todos los usuarios."""
    conn = get_db_connection()
    if conn is None: return jsonify({"error": "Error de conexión a la base de datos"}), 500

    # dictionary=True devuelve resultados como diccionarios de Python
    cursor = conn.cursor(dictionary=True) 
    cursor.execute("SELECT id, nombre, correo, fecha_registro FROM usuarios")
    usuarios = cursor.fetchall()
    cursor.close()
    conn.close()

    # Aplicar el formateo de fecha a cada usuario
    usuarios = [jsonify_user(user) for user in usuarios]
    
    return jsonify(usuarios)

# 1.5.GET por ID (Obtener un solo usuario)
@app.route('/usuarios/<int:id>', methods=['GET'])
def get_usuario_by_id(id):
    """Obtiene un único usuario por su ID."""
    conn = get_db_connection()
    if conn is None: return jsonify({"error": "Error de conexión a la base de datos"}), 500

    cursor = conn.cursor(dictionary=True)
    try:
        query = "SELECT id, nombre, correo, fecha_registro FROM usuarios WHERE id = %s"
        cursor.execute(query, (id,))
        usuario = cursor.fetchone() # Usamos fetchone() para un solo registro

        if usuario is None:
            return jsonify({"message": f"Usuario con ID {id} no encontrado"}), 404
        
        # Formatear la fecha antes de enviarla
        usuario = jsonify_user(usuario)
        
        return jsonify(usuario)

    except mysql.connector.Error as err:
        return jsonify({"error": f"Error al consultar: {err}"}), 500
    finally:
        cursor.close()
        conn.close()

# 2. POST (Crear un nuevo usuario)
@app.route('/usuarios', methods=['POST'])
def add_usuario():
    """Crea un nuevo usuario."""
    data = request.get_json()
    nombre = data.get('nombre')
    correo = data.get('correo')
    # Permite enviar la fecha, si no se envía, usa la fecha actual
    fecha_registro = data.get('fecha_registro', date.today().isoformat()) 

    if not nombre or not correo:
        return jsonify({"error": "Faltan datos requeridos (nombre o correo)."}), 400
    
    conn = get_db_connection()
    if conn is None: return jsonify({"error": "Error de conexión a la base de datos"}), 500
    
    cursor = conn.cursor()
    try:
        query = "INSERT INTO usuarios (nombre, correo, fecha_registro) VALUES (%s, %s, %s)"
        cursor.execute(query, (nombre, correo, fecha_registro))
        conn.commit()
        
        return jsonify({"message": "Usuario creado exitosamente", "id": cursor.lastrowid}), 201
    
    except mysql.connector.Error as err:
        conn.rollback()
        # Puedes añadir lógica aquí para manejar correos duplicados si lo deseas
        return jsonify({"error": f"Error al insertar: {err}"}), 500
    finally:
        cursor.close()
        conn.close()

# 3. PUT (Actualizar un usuario por ID)
@app.route('/usuarios/<int:id>', methods=['PUT'])
def update_usuario(id):
    """Actualiza un usuario existente por ID."""
    data = request.get_json()
    nombre = data.get('nombre')
    correo = data.get('correo')
    
    conn = get_db_connection()
    if conn is None: return jsonify({"error": "Error de conexión a la base de datos"}), 500

    cursor = conn.cursor()
    
    # Construir la consulta dinámicamente
    updates = []
    params = []
    if nombre:
        updates.append("nombre = %s")
        params.append(nombre)
    if correo:
        updates.append("correo = %s")
        params.append(correo)
    
    if not updates:
        return jsonify({"error": "No se proporcionaron datos para actualizar."}), 400
        
    params.append(id) 
    
    try:
        query = "UPDATE usuarios SET " + ", ".join(updates) + " WHERE id = %s"
        cursor.execute(query, tuple(params))
        conn.commit()

        if cursor.rowcount == 0:
            return jsonify({"message": "Usuario no encontrado o sin cambios"}), 404
        
        return jsonify({"message": "Usuario actualizado exitosamente"}), 200

    except mysql.connector.Error as err:
        conn.rollback()
        return jsonify({"error": f"Error al actualizar: {err}"}), 500
    finally:
        cursor.close()
        conn.close()

# 4. DELETE (Eliminar un usuario por ID)
@app.route('/usuarios/<int:id>', methods=['DELETE'])
def delete_usuario(id):
    """Elimina un usuario por ID y reajusta el AUTO_INCREMENT."""
    conn = get_db_connection()
    if conn is None:
        return jsonify({"error": "Error de conexión a la base de datos"}), 500

    cursor = conn.cursor()
    try:
        query = "DELETE FROM usuarios WHERE id = %s"
        cursor.execute(query, (id,))
        conn.commit()

        if cursor.rowcount == 0:
            return jsonify({"message": "Usuario no encontrado"}), 404

        # 🟩 Reajustar AUTO_INCREMENT automáticamente
        cursor.execute("SELECT IFNULL(MAX(id), 0) + 1 FROM usuarios")
        next_id = cursor.fetchone()[0]
        cursor.execute(f"ALTER TABLE usuarios AUTO_INCREMENT = {next_id}")
        conn.commit()

        return jsonify({"message": "Usuario eliminado y AUTO_INCREMENT reajustado"}), 200

    except mysql.connector.Error as err:
        conn.rollback()
        return jsonify({"error": f"Error al eliminar: {err}"}), 500
    finally:
        cursor.close()
        conn.close()


if __name__ == '__main__':
    app.run(debug=True)