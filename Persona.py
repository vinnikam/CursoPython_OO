# Clase persona
class Persona:
    __slots__ = ['__nombre', '__edad']

    def __init__(self):
        self.__nombre = ""
        self.__edad = 0

    # Getter para nombre
    @property
    def nombre(self):
        return self.__nombre

    # Setter para nombre
    @nombre.setter
    def nombre(self, valor):
        self.__nombre = valor.strip()

    # Getter para edad
    @property
    def edad(self):
        return self.__edad

    # Setter para edad
    @edad.setter
    def edad(self, valor):
        self.__edad = valor