"""
CREAR UNA CLASE 'Persona' CON LOS ATRIBUTOS: nombre, edad
* LOS 'setters' Y 'getters' PARA CADA UNO DE LOS ATRIBUTOS
* mostrar(): MUESTRA LOS DATOS DE LA PERSONA
* mayor_edad(): DEVUELVE UN VALOR LÓGICO INDICANDO SI ES MAYOR DE EDAD

CREATE A 'Person' CLASS WITH ATTRIBUTES: nombre (name), edad (age)
* 'setters' AND 'getters' FOR EACH ATTRIBUTE
* mostrar(): SHOWS THE PERSON'S DATA
* mayor_edad(): RETURNS A BOOLEAN INDICATING IF THEY ARE AN ADULT
"""

class Persona:

    # Constructor con valores por defecto -> Constructor with default values
    def __init__(self, nombre=None, edad=None):
        self._nombre = nombre
        self._edad = edad

    @property  # Getter para nombre -> Getter for name
    def nombre(self):
        return self._nombre

    @nombre.setter  # Setter para nombre -> Setter for name
    def nombre(self, nuevo_nombre):
        self._nombre = nuevo_nombre

    @property  # Getter para edad -> Getter for age
    def edad(self):
        return self._edad

    @edad.setter  # Setter para edad -> Setter for age
    def edad(self, nueva_edad):
        self._edad = nueva_edad

    # Muestra los atributos guardados -> Shows stored attributes
    def mostrar(self):
        print(self.__dict__)

    # Verifica si la edad es 18 o mayor -> Checks if age is 18 or older
    def mayor_edad(self):
        if self._edad >= 18:
            return True
        else:
            return False


# Crear instancia y probar métodos -> Create instance and test methods
persona1 = Persona('Jaider', 23)
print("Es mayor de edad -> Is adult:", persona1.mayor_edad())
persona1.mostrar()
