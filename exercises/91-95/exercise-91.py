"""
FILTRAR NÚMEROS PARES DE UNA LISTA UTILIZANDO 'filter()'
EXPLICACIÓN: Ya hemos trabajado con funciones map, lambda y ahora vamos a trabajar con la función filter(). La función filter() se utiliza para filtrar elementos de una lista según una condición específica. En este caso, queremos filtrar los números pares de una lista de números enteros.

"FILTERING EVEN NUMBERS FROM A LIST USING `filter()`

EXPLANATION: We have already worked with the `map()` and `lambda` functions, and now we are going to work with the `filter()` function. The `filter()` function is used to filter elements from a list based on a specific condition. In this case, we want to filter the even numbers from a list of integers."

"""

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = list(filter(lambda number: number % 2 == 0, numbers)) # Al igual que map(), filter() también puede recibir una función y un iterable. La función que se pasa a filter() debe devolver True o False para cada elemento del iterable. En este caso, queremos devolver True si el número es par y False si es impar.
# "Like `map()`, `filter()` can also receive a function and an iterable. The function passed to `filter()` must return `True` or `False` for each element in the iterable. In this case, we want to return `True` if the number is even and `False` if it is odd."

print(numbers) # Imprime la lista original de números -> Prints the original list
print(even_numbers) # Imprime la lista de números pares filtrados -> Prints the filtered even numbers
