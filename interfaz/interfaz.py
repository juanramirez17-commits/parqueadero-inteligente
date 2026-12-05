
import tkinter as tk


class Interfaz:

    def __init__(self, ventana, parqueadero, historial, alerta, conexion):

        self.ventana = ventana
        self.parqueadero = parqueadero
        self.historial = historial
        self.alerta = alerta
        self.conexion = conexion

        self.estados_anteriores = {}

        self.ventana.title("Parqueadero Inteligente")
        self.ventana.geometry("700x680")
        self.ventana.configure(bg="#eeeeee")
        self.ventana.resizable(False, False)

        self.crear_elementos()
        self.actualizar()

    # Crear los elementos de la ventana
    def crear_elementos(self):

        titulo = tk.Label(
            self.ventana,
            text="PARQUEADERO INTELIGENTE",
            font=("Arial", 18, "bold"),
            bg="#eeeeee"
        )
        titulo.pack(pady=10)

        self.conexion_texto = tk.Label(
            self.ventana,
            text="Conectando al servidor MQTT...",
            font=("Arial", 11, "bold"),
            bg="#eeeeee"
        )
        self.conexion_texto.pack(pady=4)

        self.etiquetas = []

        for espacio in self.parqueadero.espacios:

            marco = tk.Frame(
                self.ventana,
                bg="white",
                padx=15,
                pady=8
            )
            marco.pack(pady=5, padx=30, fill="x")

            etiqueta = tk.Label(
                marco,
                text="Sin lectura",
                font=("Arial", 13, "bold"),
                bg="white"
            )
            etiqueta.pack(side="left", padx=10)

            self.etiquetas.append(etiqueta)

        self.boton_actualizar = tk.Button(
            self.ventana,
            text="Solicitar actualizacion",
            command=self.solicitar_actualizacion
        )
        self.boton_actualizar.pack(pady=7)

        self.contador = tk.Label(
            self.ventana,
            text="Espacios libres: 0 | Ocupados: 0",
            font=("Arial", 12),
            bg="#eeeeee"
        )
        self.contador.pack(pady=6)

        self.mensaje = tk.Label(
            self.ventana,
            text="Esperando sensores...",
            font=("Arial", 12, "bold"),
            bg="#eeeeee"
        )
        self.mensaje.pack(pady=4)

        tk.Label(
            self.ventana,
            text="Historial de eventos",
            font=("Arial", 12, "bold"),
            bg="#eeeeee"
        ).pack(pady=4)

        self.lista = tk.Listbox(
            self.ventana,
            width=75,
            height=7
        )
        self.lista.pack(pady=4)

        self.boton_limpiar = tk.Button(
            self.ventana,
            text="Limpiar historial",
            command=self.limpiar_historial
        )
        self.boton_limpiar.pack(pady=8)

    # Solicitar una nueva lectura a la ESP32
    def solicitar_actualizacion(self):

        if self.conexion.enviar_comando("solicitar_estado"):

            evento = self.historial.agregar_evento(
                "Solicitud de actualizacion enviada a la ESP32"
            )

            self.lista.insert(tk.END, evento)

        else:

            self.mensaje.config(
                text="No se pudo enviar la solicitud"
            )

    # Recibir los datos enviados por MQTT
    def recibir_datos(self):

        for espacio in self.parqueadero.espacios:

            tema = "parqueadero/espacio" + str(espacio.numero)

            if tema in self.conexion.estados:

                datos = self.conexion.estados[tema]

                espacio.sensor.actualizar_datos(datos)

                estado = datos.get("estado", "SIN_LECTURA")

                if self.estados_anteriores.get(tema) != estado:

                    if estado in ["OCUPADO", "DISPONIBLE"]:

                        mensaje = (
                            "Espacio " + str(espacio.numero)
                            + ": " + estado
                        )

                        evento = self.historial.agregar_evento(mensaje)

                        self.lista.insert(tk.END, evento)

                    self.estados_anteriores[tema] = estado

    # Actualizar la ventana
    def actualizar(self):

        self.recibir_datos()

        if self.conexion.conectado:

            self.conexion_texto.config(
                text="Conexion MQTT: CONECTADA",
                fg="green"
            )

        else:

            self.conexion_texto.config(
                text="Conexion MQTT: DESCONECTADA",
                fg="red"
            )

        for i, espacio in enumerate(self.parqueadero.espacios):

            ocupado = espacio.actualizar_estado()
            distancia = espacio.sensor.leer_distancia()

            if ocupado is True:

                texto = f"Espacio {espacio.numero}: OCUPADO"
                color = "red"

            elif ocupado is False:

                texto = f"Espacio {espacio.numero}: LIBRE"
                color = "green"

            else:

                texto = f"Espacio {espacio.numero}: SIN LECTURA"
                color = "gray"

            if distancia is not None:

                texto += f" | {distancia} cm"

            self.etiquetas[i].config(
                text=texto,
                fg=color
            )

        libres = self.parqueadero.contar_libres()
        ocupados = self.parqueadero.contar_ocupados()

        self.contador.config(
            text=f"Espacios libres: {libres} | Ocupados: {ocupados}"
        )

        mensaje = self.alerta.verificar_parqueadero(
            self.parqueadero.espacios
        )

        self.mensaje.config(text=mensaje)

        self.ventana.after(1000, self.actualizar)

    # Limpiar el historial
    def limpiar_historial(self):

        self.historial.limpiar()

        self.lista.delete(0, tk.END)
