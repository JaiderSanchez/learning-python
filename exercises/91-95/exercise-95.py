
"""
FILTRAR ELEMENTOS QUE SON LISTAS UTILIZANDO 'filter()'
FILTER ELEMENTS THAT ARE LISTS USING 'filter()'
"""

mixed_items = [1, 2, [3, 4], ["a", "b"], 5]

# 'isinstance()' comprueba si un objeto es una instancia de una clase o de alguna de sus subclases. En este caso, verificamos si cada elemento es de tipo list. 'filter()' conserva únicamente los elementos que son listas.
# "`isinstance()` checks if an object is an instance of a class or one of its subclasses. In this case, we check if each element is of type `list`. `filter()` keeps only the elements that are lists."


list_items = list(filter(lambda item: isinstance(item, list), mixed_items))

print(mixed_items)  # Imprime la lista original. -> Prints the original list.
print(list_items)  # Imprime la lista de elementos que son listas. -> Prints the list of elements that are lists.
