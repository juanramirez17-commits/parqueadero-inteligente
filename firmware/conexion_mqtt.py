
import json
import paho.mqtt.client as mqtt


# Datos del servidor MQTT
BROKER = "test.mosquitto.org"
PUERTO = 1883

# Temas del parqueadero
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

    # Conectar al servidor MQTT
    def conectar(self):
        try:
            self.cliente.connect(BROKER, PUERTO, 60)
            self.cliente.loop_start()
            return True

        except Exception as error:
            print("Error al conectar MQTT:", error)
            return False

    # Cuando se conecta al servidor
    def al_conectar(self, cliente, datos, flags, razon, propiedades):
        if razon == 0:
            self.conectado = True
            print("Python conectado al servidor MQTT")

            cliente.subscribe("parqueadero/espacio1")
            cliente.subscribe("parqueadero/espacio2")
            cliente.subscribe("parqueadero/espacio3")
            cliente.subscribe(TEMA_GENERAL)

    # Cuando se pierde la conexión
    def al_desconectar(self, cliente, datos, flags, razon, propiedades):
        self.conectado = False
        print("Se perdió la conexión MQTT")

    # Recibir información de la ESP32
    def al_recibir_mensaje(self, cliente, datos, mensaje):
        try:
            tema = mensaje.topic
            informacion = json.loads(mensaje.payload.decode())

            self.estados[tema] = informacion

            print("Mensaje recibido:", tema, informacion)

        except Exception as error:
            print("Error al recibir mensaje:", error)

    # Enviar un comando a la ESP32
    def enviar_comando(self, comando):
        if not self.conectado:
            print("No hay conexión MQTT")
            return False

        try:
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

    # Cerrar conexión
    def desconectar(self):
        self.cliente.loop_stop()
        self.cliente.disconnect()
        self.conectado = False
