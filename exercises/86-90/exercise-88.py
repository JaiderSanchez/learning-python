"""
VERIFICAR SI UN NÚMERO ES PAR USANDO lambda
CHECK IF A NUMBER IS EVEN USING lambda
"""

# Predicado: función que devuelve True o False según si el residuo al dividir entre 2 es 0 ->
# Predicate: function returning True or False based on whether remainder divided by 2 is 0
is_even = lambda number: number % 2 == 0

print(is_even(5))
