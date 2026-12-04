
import tkinter as tk

from modelo.sensores import Sensor
from modelo.espacios import Espacio, Parqueadero
from modelo.historial import Historial
from modelo.alertas import Alerta
from interfaz.interfaz import Interfaz
from conexion_mqtt import ConexionMQTT


def iniciar_programa():

    ventana = tk.Tk()

    # Crear los sensores
    sensor1 = Sensor(1)
    sensor2 = Sensor(2)
    sensor3 = Sensor(3)

    # Crear los espacios
    espacio1 = Espacio(1, sensor1)
    espacio2 = Espacio(2, sensor2)
    espacio3 = Espacio(3, sensor3)

    # Crear el parqueadero
    parqueadero = Parqueadero([
        espacio1,
        espacio2,
        espacio3
    ])

    # Crear el historial y las alertas
    historial = Historial()
    alerta = Alerta()

    # Conectar con MQTT
    conexion = ConexionMQTT()
    conexion.conectar()

    # Crear la interfaz
    Interfaz(
        ventana,
        parqueadero,
        historial,
        alerta,
        conexion
    )

    # Cerrar la conexion al salir
    def cerrar_programa():
        conexion.desconectar()
        ventana.destroy()

    ventana.protocol("WM_DELETE_WINDOW", cerrar_programa)

    ventana.mainloop()


if __name__ == "__main__":
    iniciar_programa()
