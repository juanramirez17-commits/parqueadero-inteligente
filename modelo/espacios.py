
class Espacio:
    def __init__(self, numero, sensor):
        self.numero = numero
        self.sensor = sensor
        self.ocupado = False

    def actualizar_estado(self):
        distancia = self.sensor.leer_distancia()
        self.ocupado = distancia <= 20
        return self.ocupado

    def cambiar_estado(self):
        self.sensor.cambiar_distancia()
        return self.actualizar_estado()


class Parqueadero:
    def __init__(self, espacios):
        self.espacios = espacios

    def contar_libres(self):
        return sum(1 for espacio in self.espacios
                   if not espacio.actualizar_estado())

    def contar_ocupados(self):
        return sum(1 for espacio in self.espacios
                   if espacio.actualizar_estado())
