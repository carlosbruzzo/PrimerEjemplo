import sqlite3

# Conexión a la base de datos (asegurate de tener esto arriba)
conexion = sqlite3.connect("tecnologias.db")  # O el nombre que tenga tu BD
cursor = conexion.cursor()


# --- 1. LEER (Ver registros) ---
def mostrar_registros():
    cursor.execute("SELECT id, tipo, nombre, creador, anio_lanzamiento, activo FROM software")
    filas = cursor.fetchall()

    print("\n" + "-" * 30 + " LISTA DE TECNOLOGÍAS " + "-" * 30)
    # Cabecera y datos alineados a 45 caracteres para el creador
    print(f"{'ID':<4} | {'Tipo':<18} | {'Nombre':<12} | {'Creador':<45} | {'Año':<6} | {'Activo'}")
    print("-" * 100)

    for fila in filas:
        activo_texto = "Sí" if fila[5] == 1 else "No"
        print(f"{fila[0]:<4} | {fila[1]:<18} | {fila[2]:<12} | {fila[3]:<45} | {fila[4]:<6} | {activo_texto}")
    print("-" * 100 + "\n")


# --- 2. CREAR (Insertar registro) ---
def insertar_registro():
    print("\n--- NUEVO INGRESO ---")
    tipo = input("Tipo (ej. Lenguaje, Sistema operativo): ")
    nombre = input("Nombre de la tecnología: ")
    creador = input("Creador/es: ")
    anio = input("Año de lanzamiento: ")
    activo = input("¿Está activo actualmente? (s/n): ").lower()

    # Convertimos el activo a 1 o 0 para la base de datos
    activo_val = 1 if activo == 's' else 0

    try:
        cursor.execute("""
            INSERT INTO software (tipo, nombre, creador, anio_lanzamiento, activo) 
            VALUES (?, ?, ?, ?, ?)
        """, (tipo, nombre, creador, anio, activo_val))
        conexion.commit()
        print("¡Registro guardado con éxito!\n")
    except Exception as e:
        print(f"Error al insertar: {e}\n")


# --- 3. MODIFICAR (Actualizar registro) ---
def modificar_registro():
    print("\n--- MODIFICAR TECNOLOGÍA ---")
    id_registro = input("Ingresá el ID del registro que querés modificar: ")

    # Primero verificamos si existe
    cursor.execute("SELECT * FROM software WHERE id = ?", (id_registro,))
    if f"¡No se encontró ningún registro con el ID {id_registro}!\n":
        print(f"¡No se encontró ningún registro con el ID {id_registro}!\n")
        return

    print("Dejá en blanco si no querés cambiar el campo.")
    nuevo_tipo = input("Nuevo Tipo: ")
    nuevo_nombre = input("Nuevo Nombre: ")
    nuevo_creador = input("Nuevo Creador: ")
    nuevo_anio = input("Nuevo Año: ")
    nuevo_activo = input("¿Activo? (s/n o enter para mantener): ").lower()

    # Traemos los datos actuales para no borrar lo que el usuario deje en blanco
    cursor.execute("SELECT tipo, nombre, creador, anio_lanzamiento, activo FROM software WHERE id = ?", (id_registro,))
    actual = cursor.fetchone()

    # Si el usuario presiona Enter, se queda con el valor actual
    tipo = nuevo_tipo if nuevo_tipo != "" else actual[0]
    nombre = nuevo_nombre if nuevo_nombre != "" else actual[1]
    creador = nuevo_creador if nuevo_creador != "" else actual[2]
    anio = nuevo_anio if nuevo_anio != "" else actual[3]

    if nuevo_activo == 's':
        activo_val = 1
    elif nuevo_activo == 'n':
        activo_val = 0
    else:
        activo_val = actual[4]

    try:
        cursor.execute("""
            UPDATE software 
            SET tipo = ?, nombre = ?, creador = ?, anio_lanzamiento = ?, activo = ? 
            WHERE id = ?
        """, (tipo, nombre, creador, anio, activo_val, id_registro))
        conexion.commit()
        print("¡Registro actualizado con éxito!\n")
    except Exception as e:
        print(f"Error al actualizar: {e}\n")


# --- 4. ELIMINAR (Borrar registro) ---
def eliminar_registro():
    print("\n--- ELIMINAR TECNOLOGÍA ---")
    id_registro = input("Ingresá el ID del registro que querés borrar: ")

    # Confirmación de seguridad
    confirmar = input(f"¿Estás seguro de que querés borrar el ID {id_registro}? (s/n): ").lower()

    if confirmar == 's':
        try:
            cursor.execute("DELETE FROM software WHERE id = ?", (id_registro,))
            conexion.commit()
            print("¡Registro eliminado correctamente!\n")
        except Exception as e:
            print(f"Error al eliminar: {e}\n")
    else:
        print("Operación cancelada.\n")


# --- MENÚ INTERACTIVO PRINCIPAL ---
while True:
    print("=== MENU DE CONTROL ===")
    print("1. Ver registros (Leer)")
    print("2. Insertar nuevo (Crear)")
    print("3. Modificar registro (Actualizar)")
    print("4. Eliminar registro (Borrar)")
    print("5. Salir")

    opcion = input("Elegí una opción (1-5): ")

    if opcion == "1":
        mostrar_registros()
    elif opcion == "2":
        insertar_registro()
    elif opcion == "3":
        modificar_registro()
    elif opcion == "4":
        eliminar_registro()
    elif opcion == "5":
        print("Cerrando conexión... ¡Chau!")
        conexion.close()
        break
    else:
        print("Opción no válida. Intentá de nuevo.\n")