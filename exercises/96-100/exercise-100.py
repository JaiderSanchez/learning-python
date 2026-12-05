"""
CONECTARSE A UNA BASE DE DATOS, HACER UNA CONSULTA Y MOSTRAR DATOS EN CONSOLA
CONNECT TO A DATABASE, RUN A QUERY, AND DISPLAY DATA IN THE CONSOLE

NOTA: Usaré el motor de base de datos PostgreSQL usando psycopg y pgAdmin 4.
NOTE: I will use the PostgreSQL database system with psycopg and pgAdmin 4.
"""

import psycopg

# 1. Datos de conexión a PostgreSQL -> PostgreSQL connection settings

db_config = {
    "host": "localhost",      # Servidor local -> Local server
    "port": 5432,             # Puerto por defecto de PostgreSQL -> Default PostgreSQL port
    "dbname": "postgres",     # Nombre de la base de datos -> Database name
    "user": "postgres",       # Usuario de PostgreSQL -> PostgreSQL user
    "password": "programador2026" # Contraseña de PostgreSQL -> PostgreSQL password
}

# 2. Consulta SQL para leer los registros de la tabla -> SQL query to read rows from the table
query = "SELECT id, name, course FROM students ORDER BY id;"

try: # Protege el programa por si escribí mal la contraseña, el servicio de PostgreSQL está apagado o la tabla aún no existe. -> "Protect the program in case I entered the password incorrectly, the PostgreSQL service is turned off, or the table does not exist yet."
    #. 3. Abrir conexión y cursor con 'with' para que se cierren solos -> Open connection and cursor with 'with' so they close automatically
    with psycopg.connect(**db_config) as connection: # Abre la conexión con PostgreSQL; el ** desempaqueta el diccionario db_config como argumentos (host=..., port=..., etc.). Al terminar el bloque, with ayuda a gestionar el cierre limpiamente. -> Open the connection to PostgreSQL; \*\* unpacks the db\_config dictionary as arguments (host=..., port=..., etc.). At the end of the block, with helps manage the connection closure cleanly.
        with connection.cursor() as cursor: # Crea un cursor, que es el objeto que envía la consulta SQL a la base de datos y recoge las respuestas. -> Create a cursor, which is the object that sends the SQL query to the database and retrieves the responses.

            # 4.Ejecutar la consulta SQL -> Execute the SQL query
            cursor.execute(query) # Envía y ejecuta la sentencia SELECT en PostgreSQL. -> Send and execute the SELECT statement in PostgreSQL.

            # 5. Obtener todas las filas devueltas -> Fetch all returned rows
            rows = cursor.fetchall() # Trae todos los resultados de la consulta como una lista de tuplas. -> Fetch all the results of the query as a list of tuples

            # 6. Mostrar los resultados en consola -> Display results in the console
            print("Students list / Lista de estudiantes:")
            for student_id, name, course in rows: # Recorre cada fila y desempaqueta sus tres columnas en variables claras para imprimirlas formateadas en consola. -> Iterate through each row and unpack its three columns into clearly named variables to print them in a formatted way in the console.

               print(f"ID: {student_id} | Name: {name} | Course: {course}")

except psycopg.Error as error: # Manejar errores de conexión o consulta sin romper el programa. -> Handle connection or query errors without crashing the program.
   
    print(f"Error de base de datos / Database error: {error}")
