
import tkinter as tk

from modelo.sensores import Sensor
from modelo.espacios import Espacio, Parqueadero
from modelo.historial import Historial
from modelo.alertas import Alerta

from interfaz.interfaz import Interfaz
from conexion_mqtt import ConexionMQTT


# Iniciar el programa principal
def iniciar_programa():

    # Crear la ventana de la aplicación
    ventana = tk.Tk()

    # Crear los tres sensores
    sensor1 = Sensor(1)
    sensor2 = Sensor(2)
    sensor3 = Sensor(3)

    # Asignar un sensor a cada espacio
    espacio1 = Espacio(1, sensor1)
    espacio2 = Espacio(2, sensor2)
    espacio3 = Espacio(3, sensor3)

    # Crear el parqueadero con sus tres espacios
    parqueadero = Parqueadero([
        espacio1,
        espacio2,
        espacio3
    ])

    # Crear los módulos de apoyo
    historial = Historial()
    alerta = Alerta()
    conexion = ConexionMQTT()

    # Conectar con el servidor MQTT
    conexion.conectar()

    # Crear la interfaz gráfica
    Interfaz(
        ventana,
        parqueadero,
        historial,
        alerta,
        conexion
    )

    # Cerrar correctamente la conexión al salir
    def cerrar_programa():

        conexion.desconectar()
        ventana.destroy()

    ventana.protocol(
        "WM_DELETE_WINDOW",
        cerrar_programa
    )

    # Mantener abierta la ventana
    ventana.mainloop()


# Ejecutar el programa
if __name__ == "__main__":

    iniciar_programa()
