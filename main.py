
import tkinter as tk

from modelo.sensores import Sensor
from modelo.espacios import Espacio, Parqueadero
from modelo.historial import Historial
from modelo.alertas import Alerta
from interfaz.interfaz import Interfaz


def iniciar_programa():
    ventana = tk.Tk()

    sensor1 = Sensor(1)
    sensor2 = Sensor(2)
    sensor3 = Sensor(3)

    espacio1 = Espacio(1, sensor1)
    espacio2 = Espacio(2, sensor2)
    espacio3 = Espacio(3, sensor3)

    parqueadero = Parqueadero([
        espacio1,
        espacio2,
        espacio3
    ])

    historial = Historial()
    alerta = Alerta()

    Interfaz(ventana, parqueadero, historial, alerta)

    ventana.mainloop()


if __name__ == "__main__":
    iniciar_programa()
