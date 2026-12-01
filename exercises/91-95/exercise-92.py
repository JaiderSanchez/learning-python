"""
FILTRAR CADENAS DE LONGITUD MAYOR QUE 3 DE UNA LISTA, USANDO 'filter()'
FILTER STRINGS WITH LENGTH GREATER THAN 3 FROM A LIST USING 'filter()'
"""

languages = [
    "Python", "Rust", "Go", "PHP", "JavaScript",
    "TypeScript", "C++", "Java", "C#", "Ruby"
]

# 'len()' devuelve la cantidad de caracteres de una cadena. 'filter()' conserva aquellas cadenas cuya longitud sea estrictamente mayor que 3.
# "`len()` returns the number of characters in a string. `filter()` keeps only those strings whose length is strictly greater than 3."
long_languages = list(filter(lambda word: len(word) > 3, languages))

print(languages)       # Imprime la lista original -> Prints the original list
print(long_languages)  # Imprime las palabras de longitud mayor a 3 -> Prints words longer than 3 characters