
from datetime import datetime


class Historial:

    def __init__(self):

        self.eventos = []

    # Registrar un nuevo evento con la hora actual
    def agregar_evento(self, mensaje):

        hora = datetime.now().strftime("%H:%M:%S")

        evento = hora + " - " + mensaje

        self.eventos.append(evento)

        return evento

    # Obtener todos los eventos registrados
    def obtener_eventos(self):

        return self.eventos

    # Eliminar todos los eventos del historial
    def limpiar(self):

        self.eventos.clear()
