"""
CREAR UNA FUNCIÓN PARA CREAR UN ARCHIVO DE TEXTO PLANO
CREATE A FUNCTION TO CREATE A PLAIN TEXT FILE
"""

# Crea un archivo vacío usando 'with open()' para cerrar el recurso automáticamente -> Creates an empty file using 'with open()' to close the resource automatically
def create_file(file_name):
    with open(file_name, "w", encoding="utf-8"):
        pass

create_file("index.txt")

# 'with' nos sirve para crear y vaciar recursos de manera óptima por eso lo vamos a utilizar. Podríamos usar open() de manera directa, pero con 'with' es más ópimo. -> 'with' is useful for creating and managing resources optimally, which is why we will use it. We could use open() directly, but 'with' is more optimal.

# EXPLICACIÓN IMPORTANTE: Esta es una manera sencilla de crear un archivo en Python. La función 'create_file' toma el nombre del archivo como argumento y utiliza la declaración 'with' para abrir el archivo en modo escritura ('w'). Si el archivo no existe, se creará automáticamente. Si ya existe, se vaciará su contenido.

# This is a simple way to create a file in Python. The 'create_file' function takes the file name as an argument and uses the 'with' statement to open the file in write mode ('w'). If the file does not exist, it will be created automatically. If it already exists, its content will be cleared.
