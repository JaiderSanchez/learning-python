"""
FILTRAR CADENAS QUE CONTIENEN UN CARÁCTER ESPECÍFICO DE UNA LISTA, USANDO 'filter()'
EXPLICACIÓN: En este ejercicio vamos a filtrar las cadenas de una lista
que contienen al menos uno de los caracteres especificados. Utilizaremos filter() junto con una función lambda
y la función incorporada any() para lograrlo.
"""

words = ["Apple", "Python", "Hola", "Mundo"]

# Tupla de caracteres a buscar -> Tuple of characters to search for
target_chars = ("A", "y")

# El operador 'in' comprueba si un carácter está presente dentro de una cadena. La expresión generadora evalúa cada carácter de la tupla. 'any()' retorna True si al menos una condición es verdadera. filter() conserva las cadenas que cumplen esa condición. -> The 'in' operator checks if a character is present within a string. The generator expression evaluates each character in the tuple. 'any()' returns True if at least one condition is true. filter() keeps the strings that meet that condition.

# Filtrar cadenas que contienen el carácter específico -> Filter strings that contain the specific character
matching_words = list(
    filter(lambda word: any(char in word for char in target_chars), words)
)

print(words) # Imprime la lista de cadenas filtradas, que son aquellas que contienen el carácter específico -> Prints the list of filtered strings, which are those that contain the specific character

print(matching_words) # Imprime la lista de cadenas filtradas, que son aquellas que contienen el carácter específico -> Prints the list of filtered strings, which are those that contain the specific character    

# EXPLICACIÓN IMPORTANTE -> Diferencia entre 'any()' y 'all()': 'any()'-> Al menos un elemento es verdadero. 'all()'-> Todos los elementos son verdaderos.
