"""
CONVERTIR UNA LISTA DE CADENAS QUE SEAN NÚMEROS A ENTEROS UTILIZANDO map()
CONVERT A LIST OF NUMERIC STRINGS TO INTEGERS USING map()
"""

numeric_strings = ["1", "2", "3", "4"]

# Convertir cada cadena de texto (str) en un entero (int) -> Convert each string (str) into an integer (int)
integers = list(map(int, numeric_strings))

print(numeric_strings)
print(integers)
