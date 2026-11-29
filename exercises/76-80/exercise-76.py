"""
CLASES, OBJETOS Y MÉTODOS:
CREAR UNA CLASE ANIMAL CON LOS ATRIBUTOS ESPECIE Y NOMBRE.
EL MÉTODO hablar() IMPRIME UN SONIDO SEGÚN LA ESPECIE.

CLASSES, OBJECTS, AND METHODS:
CREATE AN ANIMAL CLASS WITH SPECIES AND NAME ATTRIBUTES.
THE speak() METHOD PRINTS A SOUND BASED ON THE SPECIES.
"""

class Animal:

    # Constructor para inicializar especie y nombre -> Constructor to initialize species and name
    def __init__(self, especie, nombre):
        self.especie = especie
        self.nombre = nombre

    # Método para imprimir el sonido según la especie -> Method to print the sound according to the species
    def hablar(self):
        if self.especie == 'perro':
            print("Guau -> Woof")
        elif self.especie == 'gato':
            print("Miau -> Meow")
        else:
            print(".....")


# Crear objetos de la clase Animal -> Create Animal objects
perro = Animal('perro', 'Solovino')
gato = Animal('gato', 'gato')

# Llamar al método hablar -> Call the hablar method
perro.hablar()
gato.hablar()

# Mostrar atributos del objeto perro -> Show attributes of the perro object
print(perro.__dict__)
