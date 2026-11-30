"""
CONTAR EL NÚMERO DE VOCALES EN UNA LISTA DE PALABRAS UTILIZANDO map()
COUNT THE NUMBER OF VOWELS IN A LIST OF WORDS USING map()
"""


# Cuenta cuántas vocales tiene una palabra -> Counts how many vowels a word has
def count_vowels(word):
    # lower() pasa la letra a minúscula -> lower() converts the letter to lowercase
    # in revisa si está dentro de 'aeiou' -> in checks if it is inside 'aeiou'
    # sum() acumula un 1 por cada vocal encontrada -> sum() adds 1 for each vowel found
    return sum(1 for letter in word if letter.lower() in 'aeiou')


words = ['Hola', 'mundo']

# Aplicar la función count_vowels() a cada palabra -> Apply count_vowels() to each word
vowel_counts = list(map(count_vowels, words))

print(words)
print(vowel_counts)
