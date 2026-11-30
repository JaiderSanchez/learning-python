"""
OBTENER EL CUADRADO DE LA SUMA DE DOS LISTAS DE NÚMEROS UTILIZANDO map()
GET THE SQUARE OF THE SUM OF TWO LISTS OF NUMBERS USING map()
"""


# Suma dos números y eleva el resultado al cuadrado -> Adds two numbers and squares the result
def sum_squares(first_num, second_num):
    return (first_num + second_num) ** 2


first_list = [1, 2, 3, 4]
second_list = [5, 6, 7, 8]

# map() toma un elemento de cada lista en paralelo y los pasa a la función ->
# map() takes one element from each list in parallel and passes them to the function
result = list(map(sum_squares, first_list, second_list))

print(first_list)
print(second_list)
print(result)
