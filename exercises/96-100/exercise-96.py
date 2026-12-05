"""
CREAR UNA EXCEPCIÓN PARA DETECTAR SI EL ÍNDICE DE UNA LISTA ESTÁ FUERA DE RANGO
CREATE AN EXCEPTION TO HANDLE AN OUT-OF-RANGE LIST INDEX
"""

sample_list = [1, 2, 3, 4, 5] # De lo que se trata de hacer es crear una excepción es que no te mande el error abrupto. -> The goal is to create an exception handler so that the program doesn't crash abruptly when an error occurs.

# 'Esto es un error de índice fuera de rango, pero lo que queremos es que no nos mande el error abrupto. Pero podemos hacer algo muy genial con las exepciones. ¿Qué va a pasar con la excepción?: Va a cachar el error y te lo va a decir de una manera más amigable.' -> This is an index out-of-range error, but what we want is to prevent the program from crashing abruptly. However, we can do something really cool with exceptions. What will happen with the exception? It will catch the error and display it in a friendlier way.

try: # Intenta hacer esto y sino funciona, si hay algún error, haz lo que está en el except. -> Try to execute the code in the try block, and if it fails, handle the error in the except block.

    # Intenta acceder a un índice que no existe -> Tries to access an index that does not exist
    print(sample_list[10]) 
except IndexError:
    # Captura el error de índice y muestra un mensaje amigable -> Catches the index error and shows a friendly message
    print("Error, el índice no existe en la lista, por favor ingrese un índice válido.") # 'Es una manera de ejecutar lo que es 'try - except' en Python' -> This is a way to execute the 'try - except' structure in Python
