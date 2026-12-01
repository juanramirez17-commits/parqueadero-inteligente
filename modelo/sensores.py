
class Sensor:
    def __init__(self, numero):
        self.numero = numero
        self.distancia = 80

    def leer_distancia(self):
        return self.distancia

    def cambiar_distancia(self):
        if self.distancia > 20:
            self.distancia = 10
        else:
            self.distancia = 80
