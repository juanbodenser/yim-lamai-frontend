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

# --- NUEVA RUTA(3): COMPROBAR DISPONIBILIDAD DE HORARIOS ---
@app.route('/api/disponibilidad', methods=['GET'])
def comprobar_disponibilidad():
    # 1. Recuperamos la fecha que el usuario pinche en el calendario de Vue
    fecha_solicitada = request.args.get('fecha')  # Ej: '2026-06-01'
    
    if not fecha_solicitada:
        return jsonify({'status': 'error', 'message': 'Faltan el parámetro fecha'}), 400

    # 2. Definimos los turnos fijos del centro de masajes
    horarios_totales = [
        "10:00", "11:30", "13:00", "14:30", 
        "16:00", "17:30", "19:00", "20:30"
    ]
    
    try:
        # 3. Usamos tu función auxiliar conectar_bd()
        conexion = conectar_bd()
        cursor = conexion.cursor()
        
        # 4. Buscamos qué citas están ya pilladas para esa fecha exacta
        cursor.execute("SELECT hora FROM citas WHERE fecha = ?;", (fecha_solicitada,))
        filas = cursor.fetchall()
        conexion.close()
        
        # Como usas Row, extraemos el campo 'hora' de cada fila en una lista limpia
        horas_ocupadas = [fila['hora'] for fila in filas]
        
    except Exception as e:
        # Si da error porque la base de datos está bloqueada o vacía, asumimos que no hay citas
        horas_ocupadas = []

    # 5. Cruzamos los horarios para ver cuáles están libres
    mapa_disponibilidad = []
    for hora in horarios_totales:
        esta_ocupada = hora in horas_ocupadas
        mapa_disponibilidad.append({
            'hora': hora,
            'disponible': not esta_ocupada  # Si está ocupada, disponible será False
        })

    # 6. Devolvemos el mapa de horas a Vue
    return jsonify(mapa_disponibilidad)

# --- NUEVA RUTA(2): RECIBIR UNA RESERVA EXPRESS ---
@app.route('/api/reservar', methods=['POST'])
def crear_reserva():
    datos = request.json
    
    nombre_cliente = datos.get('nombre')
    telefono_cliente = datos.get('telefono')
    email_cliente = datos.get('email')
    servicio_id = datos.get('servicio_id')
    fecha = datos.get('fecha')
    hora = datos.get('hora')

    if not nombre_cliente or not telefono_cliente or not servicio_id or not fecha or not hora:
        return jsonify({'status': 'error', 'message': 'Faltan datos obligatorios'}), 400

    try:
        conexion = sqlite3.connect('yim_lamai.db')
        cursor = conexion.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        # Buscamos si ya existe un cliente con ese teléfono O ese email
        cliente_existente = None

        cursor.execute("SELECT id FROM clientes WHERE telefono = ?;", (telefono_cliente,))
        cliente_existente = cursor.fetchone()

        if not cliente_existente and email_cliente:
            cursor.execute("SELECT id FROM clientes WHERE email = ?;", (email_cliente,))
            cliente_existente = cursor.fetchone()

        if cliente_existente:
            # Reutilizamos el cliente que ya existe
            cliente_id = cliente_existente[0]
        else:
            # Es un cliente nuevo, lo insertamos
            cursor.execute("""
                INSERT INTO clientes (nombre, telefono, email) 
                VALUES (?, ?, ?);
            """, (nombre_cliente, telefono_cliente, email_cliente))
            cliente_id = cursor.lastrowid

        # Insertamos la cita con el cliente_id (nuevo o reutilizado)
        cursor.execute("""
            INSERT INTO citas (cliente_id, servicio_id, fecha, hora) 
            VALUES (?, ?, ?, ?);
        """, (cliente_id, servicio_id, fecha, hora))

        conexion.commit()
        conexion.close()

        return jsonify({
            'status': 'success', 
            'message': '¡Reserva registrada con éxito!',
            'reserva_id': cursor.lastrowid,
            'cliente_nuevo': cliente_existente is None
        }), 201

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500
    
# --- NUEVA RUTA(4): PANEL DE ADMINISTRACIÓN - OBTENER TODAS LAS CITAS ---
@app.route('/api/admin/citas', methods=['GET'])
def obtener_todas_las_citas():
    try:
        conexion = conectar_bd()
        cursor = conexion.cursor()
        
        # La "Madre de todas las Consultas": Juntamos las 3 tablas usando los IDs
        # Ordenamos por fecha y hora para que ella vea lo más cercano primero
        consulta_sql = """
            SELECT 
                citas.id AS cita_id,
                citas.fecha,
                citas.hora,
                clientes.nombre AS cliente_nombre,
                clientes.telefono AS cliente_telefono,
                clientes.email AS cliente_email,
                servicios.nombre AS servicio_nombre,
                servicios.duracion_minutos AS servicio_duracion,
                servicios.precio AS servicio_precio
            FROM citas
            INNER JOIN clientes ON citas.cliente_id = clientes.id
            INNER JOIN servicios ON citas.servicio_id = servicios.id
            ORDER BY citas.fecha ASC, citas.hora ASC;
        """
        
        cursor.execute(consulta_sql)
        filas = cursor.fetchall()
        conexion.close()
        
        # Formateamos los datos en una lista de diccionarios limpia para Vue
        agenda_completa = []
        for fila in filas:
            agenda_completa.append({
                'id': fila['cita_id'],
                'fecha': fila['fecha'],
                'hora': fila['hora'],
                'cliente': {
                    'nombre': fila['cliente_nombre'],
                    'telefono': fila['cliente_telefono'],
                    'email': fila['cliente_email']
                },
                'servicio': {
                    'nombre': fila['servicio_nombre'],
                    'duracion': fila['servicio_duracion'],
                    'precio': fila['servicio_precio']
                }
            })
            
        return jsonify(agenda_completa), 200

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500
    
    # --- RUTA(5): PANEL DE CLIENTES ÚNICOS ---
@app.route('/api/admin/clientes', methods=['GET'])
def obtener_clientes_unicos():
    try:
        conexion = conectar_bd()
        cursor = conexion.cursor()

        # Traemos todos los clientes con su número de citas
        cursor.execute("""
            SELECT 
                clientes.id,
                clientes.nombre,
                clientes.telefono,
                clientes.email,
                COUNT(citas.id) AS total_reservas
            FROM clientes
            LEFT JOIN citas ON citas.cliente_id = clientes.id
            GROUP BY clientes.telefono, clientes.email
            ORDER BY total_reservas DESC;
        """)
        filas = cursor.fetchall()
        conexion.close()

        clientes = []
        for fila in filas:
            clientes.append({
                'id': fila['id'],
                'nombre': fila['nombre'],
                'telefono': fila['telefono'],
                'email': fila['email'] or '—',
                'total_reservas': fila['total_reservas']
            })

        return jsonify(clientes), 200

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    # Arrancamos el servidor en modo desarrollo (debug=True) para que se reinicie solo si cambias el código
    app.run(debug=True, port=5000)
