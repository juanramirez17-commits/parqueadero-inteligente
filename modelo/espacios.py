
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

    # Contar espacios libres
    def contar_libres(self):
        return sum(
            1 for espacio in self.espacios
            if espacio.actualizar_estado() is False
        )

    # Contar espacios ocupados
    def contar_ocupados(self):
        return sum(
            1 for espacio in self.espacios
            if espacio.actualizar_estado() is True
        )
