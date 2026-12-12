"""
MANEJO MODERNO DE RUTAS, ARCHIVOS Y CARPETAS CON 'pathlib'
MODERN PATH, FILE, AND FOLDER MANAGEMENT WITH 'pathlib'
"""

from pathlib import Path

# 1. Obtener la carpeta actual donde se ejecuta Python -> Get the current folder where Python is running
base_dir = Path.cwd()
print(f"Directorio base / Base directory: {base_dir}")

# 2. Construir rutas limpias usando el operador '/' -> Build clean paths using the '/' operator
notes_file = base_dir / "notas_python.txt"
if notes_file.exists() and notes_file.is_file():
    print(f"\nArchivo encontrado / File found: {notes_file}")
    print(f"Nombre completo / Full name: {notes_file.name}")
    print(f"Nombre sin extensión / Name without extension: {notes_file.stem}")
    print(f"Nombre sin extensión / Name without extension: {notes_file.stem}")
    print(f"Extensión / Extension: {notes_file.suffix}")
else:
    print(f"\nAviso: '{notes_file.name}' no está en la raíz -> Notice: '{notes_file.name}' is not in the root folder.")

# 4. Crear una subcarpeta de respaldo y guardar un archivo adentro -> Create a backup subfolder and save a file inside
backup_folder = base_dir / "06-file-handling" / "backup_logs"

# parents=True crea carpetas intermedias, exist_ok=True evita error si ya existe -> parents=True creates parent folders, exist_ok=True avoids errors if it already exists
backup_folder.mkdir(parents=True, exist_ok=True)

log_file = backup_folder / "registro.txt"
log_file.write_text("Respaldo creado con pathlib -> Backup created with pathlib\n", encoding="utf-8")

print(f"\nCarpeta y archivo listos en / Folder and file ready at:\n{log_file}")
