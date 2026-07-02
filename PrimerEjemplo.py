import sqlite3

# Conectamos (crea el archivo si no existe)
conexion = sqlite3.connect("tecnologias.db")
cursor = conexion.cursor()

# 1. Creamos la tabla con las columnas que definiste
cursor.execute("""
CREATE TABLE IF NOT EXISTS software (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tipo TEXT NOT NULL,
    nombre TEXT NOT NULL,
    creador TEXT NOT NULL,
    anio_lanzamiento INTEGER NOT NULL,
    activo INTEGER NOT NULL
)
""")

# 2. Insertamos el registro de Unix (Ken Thompson, 1970)
# Usamos parámetros ? por buena práctica
registro_unix = ("Sistema operativo", "Unix", "Ken Thompson", 1970, 1) # 1 es True

cursor.execute("""
INSERT INTO software (tipo, nombre, creador, anio_lanzamiento, activo)
VALUES (?, ?, ?, ?, ?)
""", registro_unix)

# Guardamos los cambios
conexion.commit()
print("¡Tabla creada y registro de Unix insertado con éxito!")

conexion.close()