"""
CREAR, LEER Y ESCRIBIR INFORMACIÓN EN UN ARCHIVO '.txt' USANDO POO
CREATE, READ, AND WRITE INFORMATION IN A '.txt' FILE USING OOP
"""

class FileManager:

    def __init__(self):
        self.file_name = ""
        self.content = ""

    # Asigna el nombre del archivo -> Sets the file name
    def set_file_name(self, name):
        self.file_name = name

    # Asigna el contenido a escribir -> Sets the content to write
    def set_content(self, text):
        self.content = text

    # Crea el archivo vacío -> Creates the empty file
    def create_file(self):
        with open(self.file_name, "w", encoding="utf-8"):
            pass

    # Escribe el contenido en el archivo -> Writes the content to the file
    def write_content(self):
        with open(self.file_name, "w", encoding="utf-8") as file:
            file.write(self.content)

    # Lee y retorna todo el contenido del archivo -> Reads and returns all content from the file
    def read_file(self):
        with open(self.file_name, "r", encoding="utf-8") as file:
            data = file.read()
        return data


file_manager = FileManager()
file_manager.set_file_name("file.txt")
file_manager.set_content(
    "Hi parcero! How are you? Today we are going to complete 100 programming exercises in Python."
)
file_manager.create_file()
file_manager.write_content()
print(file_manager.read_file())

# EXPLICACIÓN IMPORTANTE: 'Con este pequeño programa podemos hacer nuestras variantes para hacer un pequeño gestor por consola. Hay que investigar lo más avanzado, investigar más métodos obviamente y hay que ir viendo como algunas y hay que ir viendo como algunas validaciones, pero esto es lo básico de archivos y podemos agarrar camino.'
