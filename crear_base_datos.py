import sqlite3

def inicializar_bd_yim_lamai():
    # 1. Creamos la base de datos con el nombre real de la tienda
    conexion = sqlite3.connect('yim_lamai.db')
    cursor = conexion.cursor()

    # Activamos claves foráneas para mantener la lógica y seguridad de los datos
    cursor.execute("PRAGMA foreign_keys = ON;")

    # 2. Creamos las tablas necesarias
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS servicios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            duracion_minutos INTEGER NOT NULL,
            precio REAL NOT NULL
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            telefono TEXT NOT NULL,
            email TEXT
        );
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS citas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            servicio_id INTEGER NOT NULL,
            fecha TEXT NOT NULL,      -- Formato: 'YYYY-MM-DD'
            hora TEXT NOT NULL,       -- Formato: 'HH:MM'
            FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE CASCADE,
            FOREIGN KEY (servicio_id) REFERENCES servicios(id)
        );
    """)

    # 3. Vaciamos la tabla de servicios antes de llenarla para evitar duplicados si lo ejecutas varias veces
    cursor.execute("DELETE FROM servicios;")

    # 4. Lista real de tratamientos de Yim Lamai (con precios estimados)
    menu_tratamientos = [
        # --- MENÚ DE TRATAMIENTOS ---
        ('Masaje Balinés', 'Un masaje suave y delicado para una relajación profunda y confort total.', 60, 50.00),
        ('Masaje Balinés', 'Un masaje suave y delicado para una relajación profunda y confort total.', 90, 70.00),
        ('Masaje Balinés', 'Un masaje suave y delicado para una relajación profunda y confort total.', 120, 90.00),

        ('Masaje Thai con aceite', 'Un masaje tailandés con aceites para una relajación profunda y equilibrio total.', 60, 55.00),
        ('Masaje Thai con aceite', 'Un masaje tailandés con aceites para una relajación profunda y equilibrio total.', 90, 75.00),
        ('Masaje Thai con aceite', 'Un masaje tailandés con aceites para una relajación profunda y equilibrio total.', 120, 95.00),

        ('Masaje Thai Aromático', 'La essencia de la aromaterapia tailandesa para calmar cuerpo y mente.', 60, 60.00),
        ('Masaje Thai Aromático', 'La essencia de la aromaterapia tailandesa para calmar cuerpo y mente.', 90, 80.00),
        ('Masaje Thai Aromático', 'La essencia de la aromaterapia tailandesa para calmar cuerpo y mente.', 120, 100.00),

        ('Masaje Tradicional Tailandés', 'Un masaje tradicional tailandés sin aceites para una relajación profunda y equilibrio total.', 60, 50.00),
        ('Masaje Tradicional Tailandés', 'Un masaje tradicional tailandés sin aceites para una relajación profunda y equilibrio total.', 90, 70.00),
        ('Masaje Tradicional Tailandés', 'Un masaje tradicional tailandés sin aceites para una relajación profunda y equilibrio total.', 120, 90.00),

        ('Masaje de tejido profundo', 'Un tratamiento de tejido profundo que actúa sobre las capas musculares para una relajación profunda y duradera.', 60, 65.00),
        ('Masaje de tejido profundo', 'Un tratamiento de tejido profundo que actúa sobre las capas musculares para una relajación profunda and duradera.', 90, 85.00),
        ('Masaje de tejido profundo', 'Un tratamiento de tejido profundo que actúa sobre las capas musculares para una relajación profunda and duradera.', 120, 105.00),

        ('Masaje Mahad Thai', 'Basada en la rica tradición tailandesa de la medicina herbal, esta terapia combina masaje con compresas herbales calientes.', 90, 85.00),
        ('Masaje Mahad Thai', 'Basada en la rica tradición tailandesa de la medicina herbal, esta terapia combina masaje con compresas herbales calientes.', 120, 110.00),

        # --- EXPERIENCIA DE SERVICIO ---
        ('Masaje anti-estrés', 'Tratamiento enfocado en liberar tensiones acumuladas.', 30, 30.00),
        ('Masaje anti-estrés', 'Tratamiento enfocado en liberar tensiones acumuladas.', 45, 40.00),
        ('Masaje anti-estrés', 'Tratamiento enfocado en liberar tensiones acumuladas.', 60, 50.00),

        ('Masaje de pies y piernas', 'Enfocado en aliviar la pesadez y mejorar la circulación.', 30, 25.00),
        ('Masaje de pies y piernas', 'Enfocado en aliviar la pesadez y mejorar la circulación.', 45, 35.00),
        ('Masaje de pies y piernas', 'Enfocado en aliviar la pesadez y mejorar la circulación.', 60, 45.00),

        ('Masaje de cabeza', 'Ideal para aliviar dolores de cabeza por tensión y estrés.', 30, 25.00),
        ('Masaje de cabeza', 'Ideal para aliviar dolores de cabeza por tensión y estrés.', 45, 35.00),
        ('Masaje de cabeza', 'Ideal para aliviar dolores de cabeza por tensión y estrés.', 60, 45.00),

        # --- TRATAMIENTOS FACIALES ---
        ('Facial colágen de capullo Tailandés', 'Tratamiento de lujo con extracto de capullo de seda que exfolia suavemente, reduce manchas y deja la piel suave y renovada.', 40, 45.00),
        ('Facial colágen de capullo Tailandés', 'Tratamiento de lujo con extracto de capullo de seda que exfolia suavemente, reduce manchas y deja la piel suave y renovada.', 60, 60.00),

        ('Facial Tailandés con aloe vera', 'Tratamiento facial de aloe vera para calmar, hidratar y revitalizar la piel con suavidad.', 40, 40.00),
        ('Facial Tailandés con aloe vera', 'Tratamiento facial de aloe vera para calmar, hidratar y revitalizar la piel con suavidad.', 60, 55.00),

        ('Facial desintoxicante con carbón activado', 'Tratamiento facial detox de carbón para purificar la piel, eliminar impurezas y aportar frescura.', 40, 40.00),
        ('Facial desintoxicante con carbón activado', 'Tratamiento facial detox de carbón para purificar la piel, eliminar impurezas y aportar frescura.', 60, 55.00)
    ]

    # Insertamos todos los masajes en la base de datos de una sola vez
    cursor.executemany(
        "INSERT INTO servicios (nombre, descripcion, duracion_minutos, precio) VALUES (?, ?, ?, ?);", 
        menu_tratamientos
    )

    conexion.commit()
    conexion.close()
    print("¡Base de datos 'yim_lamai.db' creada de forma impecable con todos sus servicios!")

if __name__ == "__main__":
    inicializar_bd_yim_lamai()