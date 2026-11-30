"""
COMPROBAR SI UNA PALABRA ES PALÍNDROMO USANDO lambda
CHECK IF A WORD IS A PALINDROME USING lambda

NOTA: Combina lower() para ignorar mayúsculas y slicing [::-1] para invertir el texto.
NOTE: Combines lower() to ignore case and slicing [::-1] to reverse the text.
"""

# Compara el texto en minúsculas con su versión invertida -> Compares lowercase text with its reversed version
is_palindrome = lambda word: word.lower() == word.lower()[::-1]

print(is_palindrome("radar"))
print(is_palindrome("Radar"))
print(is_palindrome("python"))
