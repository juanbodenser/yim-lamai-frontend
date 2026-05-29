from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# Función auxiliar para conectarnos a la base de datos de Yim Lamai
def conectar_bd():
    conexion = sqlite3.connect('yim_lamai.db')
    # Esto sirve para que SQLite nos devuelva los datos como diccionarios (clave: valor) 
    # en lugar de tuplas simples. Así es más fácil trabajar con ellos.
    conexion.row_factory = sqlite3.Row
    return conexion

# --- NUESTRA PRIMERA RUTA(1) (API) ---
# Cuando alguien (o tu web en Vue) entre a '/api/servicios', ejecutaremos esto:
@app.route('/api/servicios', methods=['GET'])
def obtener_servicios():
    conexion = conectar_bd()
    cursor = conexion.cursor()
    
    # Le pedimos a la base de datos todos los servicios
    cursor.execute("SELECT id, nombre, descripcion, duracion_minutos, precio FROM servicios;")
    filas = cursor.fetchall()
    conexion.close()
    
    # Convertimos los datos de la base de datos a una lista de Python limpia
    lista_servicios = []
    for fila in filas:
        lista_servicios.append({
            'id': fila['id'],
            'nombre': fila['nombre'],
            'descripcion': fila['descripcion'],
            'duracion': fila['duracion_minutos'],
            'precio': fila['precio']
        })
        
    # jsonify transforma esa lista de Python al formato estándar de internet: JSON
    return jsonify(lista_servicios)

# --- NUEVA RUTA(2): RECIBIR UNA RESERVA EXPRESS ---
@app.route('/api/reservar', methods=['POST'])
def crear_reserva():
    # 1. Capturamos los datos que nos envía el Frontend (Vue)
    datos = request.json
    
    nombre_cliente = datos.get('nombre')
    telefono_cliente = datos.get('telefono')
    email_cliente = datos.get('email')
    servicio_id = datos.get('servicio_id')
    fecha = datos.get('fecha')
    hora = datos.get('hora')

    # Validación básica (Lógica de control: si falta algo importante, paramos)
    if not nombre_cliente or not telefono_cliente or not servicio_id or not fecha or not hora:
        return jsonify({'status': 'error', 'message': 'Faltan datos obligatorios'}), 400

    try:
        conexion = sqlite3.connect('yim_lamai.db')
        cursor = conexion.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        # Paso A: Insertar el cliente en la tabla 'clientes'
        cursor.execute("""
            INSERT INTO clientes (nombre, telefono, email) 
            VALUES (?, ?, ?);
        """, (nombre_cliente, telefono_cliente, email_cliente))
        
        # El "Truco mágico": SQLite nos dice qué ID automático le ha tocado a este cliente
        cliente_id = cursor.lastrowid

        # Paso B: Insertar la cita usando el cliente_id que acabamos de conseguir
        cursor.execute("""
            INSERT INTO citas (cliente_id, servicio_id, fecha, hora) 
            VALUES (?, ?, ?, ?);
        """, (cliente_id, servicio_id, fecha, hora))

        # Guardamos los cambios definitivamente en el archivo .db
        conexion.commit()
        conexion.close()

        return jsonify({
            'status': 'success', 
            'message': '¡Reserva Express registrada con éxito!',
            'reserva_id': cursor.lastrowid
        }), 201

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    # Arrancamos el servidor en modo desarrollo (debug=True) para que se reinicie solo si cambias el código
    app.run(debug=True, port=5000)