"""
DUPLICAR CADA ELEMENTO DE UNA LISTA USANDO map() y lambda()
DUPLICATE EACH ELEMENT OF A LIST USING map() AND lambda
"""

numeros = [1, 2, 3, 4, 5]

# La función map() recibe una función y uno o varios iterables. En este caso, proporcionamos una función anónima mediante lambda, que multiplica cada elemento por 2. Posteriormente, list() convierte el iterador resultante en una lista y la asignamos a la variable duplicados.
# The `map()` function takes a function and one or more iterables. In this case, we provide an anonymous function using `lambda`, which multiplies each element by 2. Then, `list()` converts the resulting iterator into a list, which we assign to the `duplicados` variable.


duplicados = list(map(lambda x: x * 2, numeros)) # 'Usamos la función map() y dentro como nos pide una función le mandamos una anónima con lambda() y le mandamos el iterable. Después, lo convertimos en una lista y por último lo asignamos a <<duplicados>>'
# We use the `map()` function and, since it requires a function as an argument, we pass an anonymous function using `lambda()` along with the iterable. Then, we convert the result into a list and finally assign it to `duplicados`.

print(numeros)
print(duplicados)


# NOTA IMPORTANTE:
# 'Entonces, así es como nosotros podemos usar map() de una manera, o sea, hasta se puede decir más profesional, más elegante, usando lambda().'
# So, that's one way we can use map() in a more professional or, you could even say, more elegant way, by using lambda().

# 'La función también no es tan grande porque hay funciones que van a requerir más abstracción, más líneas y más cositas que a lo mejor no te quepan en un lambda(), pero es bueno revisarlo porque de manera didáctica vas a ver muchos ejemplos así y es bueno que ya lo entiendas.'
# The function itself isn't very complex either, because some functions may require more abstraction, more lines of code, and other things that might not fit into a lambda(). But it's good to go over this because, for educational purposes, you'll see many examples like this, and it's helpful to understand them.
