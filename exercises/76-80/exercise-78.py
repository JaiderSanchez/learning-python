"""
HERENCIA EN LA PROGRAMACIÓN ORIENTADA A OBJETOS (POO)
CREAR UNA CLASE 'Persona' Y OTRA 'Estudiante'
LA CLASE 'Persona' TIENE EL ATRIBUTO 'nombre' Y EL MÉTODO 'mostrar_nombre()'
LA CLASE 'Estudiante' HEREDA DE 'Persona' Y TIENE SU PROPIO MÉTODO

INHERITANCE IN OBJECT-ORIENTED PROGRAMMING (OOP)
CREATE A 'Persona' CLASS AND ANOTHER 'Estudiante' CLASS
'Persona' HAS THE 'nombre' ATTRIBUTE AND 'mostrar_nombre()' METHOD
'Estudiante' INHERITS FROM 'Persona' AND HAS ITS OWN METHOD
"""

class Persona:

    def __init__(self, nombre):
        self._nombre = nombre

    # Imprime el nombre de la persona -> Prints the person's name
    def mostrar_nombre(self):
        print(f"My name is {self._nombre}")


# Clase hija que hereda de la clase Persona -> Child class inheriting from Persona
class Estudiante(Persona):

    def __init__(self, nombre, carrera):
        # super() llama al constructor de Persona -> super() calls the Persona constructor
        super().__init__(nombre)

        # Atributo propio de Estudiante -> Own attribute of Estudiante
        self._carrera = carrera

    # Método propio de Estudiante -> Own method of Estudiante
    def mostrar_carrera(self):
        print(f"My career is {self._carrera}")


# Instanciación de la clase Estudiante -> Instantiation of Estudiante class
estudiante1 = Estudiante("Jaider", "Software Development")

# Invocación del método heredado de Persona -> Calling inherited method from Persona
estudiante1.mostrar_nombre()

# Invocación del método propio de Estudiante -> Calling own method of Estudiante
estudiante1.mostrar_carrera()

# Muestra el orden en que Python busca métodos (MRO) -> Shows the order Python searches for methods (MRO)
print(Estudiante.__mro__)
