
class Espacio:

    def __init__(self, numero, sensor):

        self.numero = numero
        self.sensor = sensor
        self.ocupado = None

    # Actualizar el estado del espacio
    def actualizar_estado(self):

        estado = self.sensor.leer_estado()

        if estado == "OCUPADO":

            self.ocupado = True

        elif estado == "DISPONIBLE":

            self.ocupado = False

        else:

            self.ocupado = None

        return self.ocupado


class Parqueadero:

    def __init__(self, espacios):

        self.espacios = espacios

    # Contar los espacios que se encuentran libres
    def contar_libres(self):

        libres = 0

        for espacio in self.espacios:

            if espacio.actualizar_estado() is False:
                libres += 1

        return libres

    # Contar los espacios que se encuentran ocupados
    def contar_ocupados(self):

        ocupados = 0

        for espacio in self.espacios:

            if espacio.actualizar_estado() is True:
                ocupados += 1

        return ocupados
