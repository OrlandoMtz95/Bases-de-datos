import mysql.connector

# Conexión 
database = mysql.connector.connect(
    host = "localhost",
    user = "root",
    passwd = "orlando",
    database = "master_python"

)

# La conexion es correcta?
# print(database)

# Cursor
cursor = database.cursor()

# Crear Base de datos
"""
cursor.execute("CREATE DATABASE IF NOT EXISTS master_python")

cursor.execute("SHOW DATABASES")

for db in cursor:
    print(db)
"""

# Crear tablas
cursor.execute("""
CREATE TABLE IF NOT EXISTS vehiculos(
    id int(10) auto_increment not null,
    marca varchar(40) not null,
    modelo varchar(40) not null,
    precio float(10,2) not null,
    CONSTRAINT pk_vehiculo PRIMARY KEY(id)

                          
)               
""")
cursor.execute("SHOW TABLES")
for table in cursor:
    print(table)

cursor.execute("INSERT INTO vehiculos VALUES(null, 'Opel'), 'Astra', 18500")