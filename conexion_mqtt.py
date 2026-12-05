
import json
import paho.mqtt.client as mqtt

# Datos del servidor MQTT
BROKER = "test.mosquitto.org"
PUERTO = 1883

# Temas utilizados por el parqueadero
TEMA_GENERAL = "parqueadero/estado_general"
TEMA_COMANDOS = "parqueadero/comandos"


class ConexionMQTT:

    def __init__(self):

        self.cliente = mqtt.Client(
            callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
            client_id="parqueadero_python_juan_2026"
        )

        self.conectado = False
        self.estados = {}

        self.cliente.on_connect = self.al_conectar
        self.cliente.on_disconnect = self.al_desconectar
        self.cliente.on_message = self.al_recibir_mensaje

    # Conectar con el servidor MQTT
    def conectar(self):

        try:
            self.cliente.connect(BROKER, PUERTO, 60)
            self.cliente.loop_start()

            return True

        except Exception as error:

            print("Error al conectar con MQTT:", error)

            self.conectado = False

            return False

    # Detectar cuando se establece la conexión
    def al_conectar(self, cliente, datos, banderas, razon, propiedades):

        if razon == 0:

            self.conectado = True

            print("Conexión MQTT establecida correctamente")

            # Suscribirse a los tres espacios
            cliente.subscribe("parqueadero/espacio1")
            cliente.subscribe("parqueadero/espacio2")
            cliente.subscribe("parqueadero/espacio3")

            # Suscribirse al estado general
            cliente.subscribe(TEMA_GENERAL)

        else:

            self.conectado = False

            print("No se pudo establecer la conexión MQTT")

    # Detectar cuando se pierde la conexión
    def al_desconectar(self, cliente, datos, razon, propiedades):

        self.conectado = False

        print("Conexión MQTT desconectada")

    # Recibir y guardar los mensajes enviados por el ESP32
    def al_recibir_mensaje(self, cliente, datos, mensaje):

        try:

            tema = mensaje.topic

            contenido = mensaje.payload.decode("utf-8")

            informacion = json.loads(contenido)

            self.estados[tema] = informacion

        except Exception as error:

            print("Error al recibir mensaje MQTT:", error)

    # Enviar comandos al ESP32
    def enviar_comando(self, comando):

        try:

            if not self.conectado:
                return False

            mensaje = json.dumps({
                "accion": comando
            })

            resultado = self.cliente.publish(
                TEMA_COMANDOS,
                mensaje
            )

            return resultado.rc == mqtt.MQTT_ERR_SUCCESS

        except Exception as error:

            print("Error al enviar comando:", error)

            return False

    # Desconectar correctamente del servidor
    def desconectar(self):

        try:

            self.cliente.loop_stop()
            self.cliente.disconnect()

            self.conectado = False

        except Exception as error:

            print("Error al desconectar MQTT:", error)
