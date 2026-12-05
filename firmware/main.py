
import time

from sensores import revisar_parqueadero, estado_espacio
from wifi import conectar_wifi
from mqtt import conectar_mqtt, enviar_datos, revisar_comandos

print("SISTEMA DE PARQUEADERO INTELIGENTE")

# Conexión a la red WiFi
while not conectar_wifi():
    print("Intentando conectar otra vez...")
    time.sleep(3)

# Conexión al servidor MQTT
while not conectar_mqtt():
    print("Intentando conectar MQTT...")
    time.sleep(3)

# Funcionamiento principal del parqueadero
while True:

    solicitud = revisar_comandos()

    if solicitud:
        print("Actualizando datos del parqueadero...")

    # Leer las distancias de los tres sensores
    distancias = revisar_parqueadero()

    # Guardar el estado y la distancia de cada espacio
    datos_espacios = {}

    for espacio, distancia in distancias.items():

        estado = estado_espacio(distancia)

        datos_espacios[espacio] = {
            "estado": estado,
            "distancia": distancia
        }

        print(espacio, ":", estado)

        if distancia is not None:
            print("Distancia:", round(distancia, 2), "cm")
        else:
            print("No se pudo obtener la distancia")

    # Enviar los estados y las distancias por MQTT
    if not enviar_datos(datos_espacios):

        print("Reconectando MQTT...")

        conectar_wifi()
        conectar_mqtt()

    # Esperar dos segundos para realizar una nueva lectura
    time.sleep(2)
