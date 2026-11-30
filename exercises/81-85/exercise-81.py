"""
ELEVAR AL CUADRADO UNA LISTA DE NÚMEROS UTILIZANDO map()
SQUARE A LIST OF NUMBERS USING map()

NOTA: Programación funcional con la función incorporada map().
NOTE: Functional programming with the built-in map() function.
"""


# Función que eleva un número al cuadrado -> Function that squares a number
def square(number):
    return number ** 2


numbers = [1, 2, 3, 4, 5]

# Aplicar la función square() a cada elemento del iterable -> Apply square() to each item in the iterable
# list() convierte el iterador resultante en una lista -> list() converts the resulting iterator into a list
squared_numbers = list(map(square, numbers))

print(numbers)
print(squared_numbers)
