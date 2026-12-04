
from umqtt.simple import MQTTClient
import json

from config import BROKER, PUERTO

cliente = None
solicitud_estado = False


# Recibir comandos desde Python
def recibir_comando(tema, mensaje):
    global solicitud_estado

    try:
        datos = json.loads(mensaje.decode())

        accion = datos.get("accion")

        if accion == "solicitar_estado":
            solicitud_estado = True
            print("Python solicito actualizar el parqueadero")

    except Exception as error:
        print("Error al recibir comando:", error)


# Conectar al servidor MQTT
def conectar_mqtt():
    global cliente

    try:
        cliente = MQTTClient(
            "parqueadero_esp32_juan",
            BROKER,
            port=PUERTO
        )

        cliente.set_callback(recibir_comando)
        cliente.connect()

        # Escuchar los comandos enviados desde Python
        cliente.subscribe("parqueadero/comandos")

        print("Conectado al servidor MQTT")
        print("Esperando comandos de Python")

        return True

    except Exception as error:
        print("Error MQTT:", error)
        cliente = None
        return False


# Revisar si llegaron comandos
def revisar_comandos():
    global cliente, solicitud_estado

    if cliente is None:
        return False

    try:
        cliente.check_msg()

        if solicitud_estado:
            solicitud_estado = False
            return True

        return False

    except Exception as error:
        print("Error revisando comandos:", error)
        return False


# Enviar estados de los espacios a Python
def enviar_datos(estados):
    global cliente

    if cliente is None:
        return False

    try:
        ocupados = 0
        disponibles = 0

        for espacio, estado in estados.items():

            if estado == "OCUPADO":
                ocupados += 1

            elif estado == "DISPONIBLE":
                disponibles += 1

            datos = {
                "estado": estado
            }

            tema = "parqueadero/" + espacio

            cliente.publish(
                tema,
                json.dumps(datos)
            )

        resumen = {
            "ocupados": ocupados,
            "disponibles": disponibles,
            "total": 3
        }

        cliente.publish(
            "parqueadero/estado_general",
            json.dumps(resumen)
        )

        return True

    except Exception as error:
        print("Error enviando datos:", error)
        cliente = None
        return False
