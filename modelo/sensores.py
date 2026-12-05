
class Sensor:

    def __init__(self, numero):

        self.numero = numero
        self.distancia = None
        self.estado = "SIN_LECTURA"

    # Guardar los datos recibidos desde la ESP32
    def actualizar_datos(self, datos):

        self.estado = datos.get("estado", "SIN_LECTURA")

        if self.estado == "SIN_LECTURA":
            self.distancia = None
        else:
            self.distancia = datos.get("distancia")

    # Consultar el estado del sensor
    def leer_estado(self):

        return self.estado

    # Consultar la distancia medida
    def leer_distancia(self):

        return self.distancia
