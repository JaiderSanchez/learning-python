"""
FILTRAR NÚMEROS NEGATIVOS DE UNA LISTA UTILIZANDO 'filter()'
FILTER NEGATIVE NUMBERS FROM A LIST USING 'filter()'
"""

numbers = [-3, 1, -5, 5, -45]

# Números negativos de la lista. Un número es negativo cuando su valor es menor que cero. -> A number is negative when its value is less than zero.
negative_numbers = list(filter(lambda number: number < 0, numbers))

print(numbers)           # Imprime la lista original -> Prints the original list
print(negative_numbers)  # Imprime la lista de números negativos filtrados -> Prints the filtered negative numbers
