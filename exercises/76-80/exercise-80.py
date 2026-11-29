
"""
OBTENER LA CANTIDAD DE MEMORIA RAM EN MI PC O LAPTOP.
EJECUTAR EN LA TERMINAL: pip install psutil
"""

# NOTA IMPORTANTE:
# Python es un lenguaje de propósito general que también permite
# desarrollar scripts de automatización e interactuar con el
# sistema operativo, de manera similar a los scripts de Shell.

import psutil


# Función para obtener la memoria RAM total en GB -> Function to get total RAM in GB
def obtener_ram():
    memoria = psutil.virtual_memory()  # Obtiene datos de memoria RAM -> Gets RAM memory data
    memoria_total = memoria.total / (1024 ** 3)  # Convierte bytes a gigabytes -> Converts bytes to gigabytes
    return memoria_total


memoria = obtener_ram()

print(f"Total de memoria RAM en mi laptop / Total RAM on my laptop: {memoria} GB")
