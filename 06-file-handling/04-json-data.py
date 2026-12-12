"""
GUARDAR Y LEER DATOS ESTRUCTURADOS CON EL MÓDULO json
SAVE AND READ STRUCTURED DATA WITH THE json MODULE
"""

import json
from pathlib import Path

# Ruta del archivo JSON dentro de 06-file-handling -> JSON file path inside 06-file-handling
json_path = Path("06-file-handling") / "student_profile.json"

# 1. Diccionario con datos estructurados (listas, booleanos, números) ->
# Dictionary with structured data (lists, booleans, numbers)
student_data = {
    "name": "Jaider",
    "language": "Python 3.12",
    "completed_exercises": 100,
    "active": True,
    "modules": [
        "01-basics",
        "02-control-flow",
        "03-functions",
        "04-data-structures",
        "05-modules-and-packages",
        "06-file-handling"
    ]
}

# 2. Guardar el diccionario en un archivo .json con json.dump() ->
# Save dictionary into a .json file using json.dump()
with open(json_path, mode="w", encoding="utf-8") as file:
    # indent=4 formatea el JSON para que sea fácil de leer; ensure_ascii=False conserva tildes ->
    # indent=4 formats the JSON for readability; ensure_ascii=False preserves accents
    json.dump(student_data, file, indent=4, ensure_ascii=False)

print(f"Archivo JSON guardado en / JSON file saved at: {json_path}")

# 3. Leer el archivo .json y convertirlo de vuelta a diccionario Python con json.load() ->
# Read the .json file and convert it back to a Python dictionary using json.load()
with open(json_path, mode="r", encoding="utf-8") as file:
    loaded_data = json.load(file)

print("\nDatos leídos desde JSON / Data read from JSON:")
print(f"Student: {loaded_data['name']} | Language: {loaded_data['language']}")
print(f"Completed exercises: {loaded_data['completed_exercises']}")
print(f"Total modules: {len(loaded_data['modules'])}")
