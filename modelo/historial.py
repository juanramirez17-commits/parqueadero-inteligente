
from datetime import datetime


class Historial:
    def __init__(self):
        self.eventos = []

    def agregar_evento(self, mensaje):
        hora = datetime.now().strftime("%H:%M:%S")
        evento = f"{hora} - {mensaje}"
        self.eventos.append(evento)
        return evento

    def obtener_eventos(self):
        return self.eventos

    def limpiar(self):
        self.eventos.clear()
