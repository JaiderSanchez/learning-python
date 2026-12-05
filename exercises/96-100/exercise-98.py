"""
ESCRIBIR CONTENIDO EN UN ARCHIVO '.html'
WRITE CONTENT TO AN '.html' FILE
"""

# Escribe texto en el archivo indicado usando el alias 'file' -> Writes text into the target file using the 'file' alias
def write_file(file_name, content):
    with open(file_name, "w", encoding="utf-8") as file: # 'Vamos a crear un alías y este alías nos va a servir para usar lo que es el método write()' -> 'We are going to create an alias, and this alias will be used to call the write() method'
        file.write(content) # 'Le pasamos el parámetro 'content' que es lo que queremos escribir en el archivo.' -> 'We pass the 'content' parameter, which is what we want to write into the file.'

write_file("index.html", "Hi World! How are You? Today we are going to complete 100 programming exercises in Python.")
