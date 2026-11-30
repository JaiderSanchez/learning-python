"""
CALCULAR LA LONGITUD DE UNA LISTA DE PALABRAS UTILIZANDO map()
CALCULATE THE LENGTH OF A LIST OF WORDS USING map()
"""

words = ["gato", "perro", "jirafa"]

# map() recibe una función y uno o varios iterables -> map() takes a function and one or more iterables
# len() devuelve la cantidad de caracteres de cada palabra -> len() returns the number of characters in each word
word_lengths = list(map(len, words))

print(words)
print(word_lengths)
