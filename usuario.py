
class Usuario:

    def __init__(self, correo: str, contrasenia: str):
        self.__correo = correo
        self.__contrasenia = contrasenia

    @property
    def correo(self):
        return self.__correo

    @property
    def contrasenia(self):
        return self.__contrasenia

    @correo.setter
    def correo(self, nuevo_correo: str):
        self.__correo = nuevo_correo

    @contrasenia.setter
    def contrasenia(self, nueva_contrasenia: str):
        self.__contrasenia = nueva_contrasenia

    def __str__(self):
        return f"Usuario: {self.__correo}"
