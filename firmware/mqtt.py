
from umqtt.simple import MQTTClient
import json

from config import BROKER, PUERTO

cliente = None
solicitud_estado = False


# Recibir los comandos enviados desde el programa de Python
def recibir_comando(tema, mensaje):

    global solicitud_estado

    try:
        datos = json.loads(mensaje.decode())

        if datos.get("accion") == "solicitar_estado":
            solicitud_estado = True

    except Exception as error:
        print("Error al recibir comando:", error)


# Conectar el ESP32 al servidor MQTT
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

        cliente.subscribe("parqueadero/comandos")

        print("MQTT conectado")

        return True

    except Exception as error:

        print("Error de conexión MQTT:", error)

        return False


# Revisar si se recibió una solicitud de actualización
def revisar_comandos():

    global solicitud_estado

    try:

        if cliente is not None:
            cliente.check_msg()

        solicitud = solicitud_estado
        solicitud_estado = False

        return solicitud

    except Exception as error:

        print("Error al revisar comandos:", error)

        return False


# Enviar los estados y las distancias de los espacios
def enviar_datos(datos_espacios):

    try:

        ocupados = 0
        disponibles = 0

        for espacio, datos in datos_espacios.items():

            estado = datos["estado"]

            if estado == "OCUPADO":
                ocupados += 1

            elif estado == "DISPONIBLE":
                disponibles += 1

            # Enviar estado y distancia del espacio
            tema = "parqueadero/" + espacio

            mensaje = json.dumps(datos)

            cliente.publish(tema, mensaje)

        # Preparar el resumen general del parqueadero
        resumen = {
            "ocupados": ocupados,
            "disponibles": disponibles,
            "total": 3
        }

        # Enviar información general
        cliente.publish(
            "parqueadero/estado_general",
            json.dumps(resumen)
        )

        return True

    except Exception as error:

        print("Error al enviar datos:", error)

        return False
