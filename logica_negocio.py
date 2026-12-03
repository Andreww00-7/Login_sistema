
from usuario import Usuario


class LogicaNegocio:

    def __init__(self, ruta_csv="usuarios.csv"):
        self.ruta_csv = ruta_csv
        self._inicializar_archivo_pruebas()

    def _inicializar_archivo_pruebas(self):

        try:
            archivo = open(self.ruta_csv, "r")
            archivo.close()

        except FileNotFoundError:
            archivo = open(self.ruta_csv, "w")
            archivo.write("correo,contrasenia\n")
            archivo.close()

    def validar_formato_correo(self, correo: str) -> bool:

        if "@" not in correo:
            return False

        partes = correo.split("@")

        if len(partes) != 2:
            return False

        if "." not in partes[1]:
            return False

        return True

    def validar_seguridad_contrasenia(self, contrasenia: str) -> bool:

        if len(contrasenia) < 8:
            return False

        mayuscula = False
        minuscula = False
        numero = False

        for caracter in contrasenia:

            if caracter.isupper():
                mayuscula = True

            if caracter.islower():
                minuscula = True

            if caracter.isdigit():
                numero = True

        if mayuscula and minuscula and numero:
            return True

        return False

    def verificar_credenciales(self, usuario_ingresado: Usuario) -> bool:

        archivo = open(self.ruta_csv, "r")

        archivo.readline()

        for linea in archivo:

            datos = linea.strip().split(",")

            if len(datos) == 2:

                correo = datos[0]
                contrasenia = datos[1]

                if (correo == usuario_ingresado.correo and
                    contrasenia == usuario_ingresado.contrasenia):

                    archivo.close()
                    return True

        archivo.close()
        return False
