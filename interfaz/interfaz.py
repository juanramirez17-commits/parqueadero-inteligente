
import tkinter as tk

class Interfaz:
    def __init__(self, ventana, parqueadero, historial, alerta):
        self.ventana = ventana
        self.parqueadero = parqueadero
        self.historial = historial
        self.alerta = alerta

        self.ventana.title("Parqueadero Inteligente")
        self.ventana.geometry("700x550")
        self.ventana.configure(bg="#eeeeee")

        self.crear_elementos()
        self.actualizar()

    def crear_elementos(self):
        titulo = tk.Label(
            self.ventana,
            text="PARQUEADERO INTELIGENTE",
            font=("Arial", 18, "bold"),
            bg="#eeeeee"
        )
        titulo.pack(pady=15)

        self.etiquetas = []

        for espacio in self.parqueadero.espacios:
            marco = tk.Frame(self.ventana, bg="white", padx=15, pady=10)
            marco.pack(pady=8, padx=30, fill="x")

            etiqueta = tk.Label(
                marco,
                text="",
                font=("Arial", 13, "bold"),
                bg="white"
            )
            etiqueta.pack(side="left", padx=10)

            self.etiquetas.append(etiqueta)

            boton = tk.Button(
                marco,
                text="Cambiar estado",
                command=lambda e=espacio: self.cambiar_espacio(e)
            )
            boton.pack(side="right", padx=10)

        self.contador = tk.Label(
            self.ventana,
            text="",
            font=("Arial", 12),
            bg="#eeeeee"
        )
        self.contador.pack(pady=10)

        self.mensaje = tk.Label(
            self.ventana,
            text="",
            font=("Arial", 12, "bold"),
            bg="#eeeeee"
        )
        self.mensaje.pack(pady=5)

        tk.Label(
            self.ventana,
            text="Historial de eventos",
            font=("Arial", 12, "bold"),
            bg="#eeeeee"
        ).pack(pady=5)

        self.lista = tk.Listbox(self.ventana, width=65, height=8)
        self.lista.pack(pady=5)

        tk.Button(
            self.ventana,
            text="Limpiar historial",
            command=self.limpiar_historial
        ).pack(pady=8)

    def cambiar_espacio(self, espacio):
        estado = espacio.cambiar_estado()

        if estado:
            mensaje = f"Espacio {espacio.numero} ocupado"
        else:
            mensaje = f"Espacio {espacio.numero} libre"

        evento = self.historial.agregar_evento(mensaje)
        self.lista.insert(tk.END, evento)

        self.actualizar()

    def actualizar(self):
        for i, espacio in enumerate(self.parqueadero.espacios):
            ocupado = espacio.actualizar_estado()

            if ocupado:
                texto = f"Espacio {espacio.numero}: OCUPADO"
                color = "red"
            else:
                texto = f"Espacio {espacio.numero}: LIBRE"
                color = "green"

            self.etiquetas[i].config(text=texto, fg=color)

        libres = self.parqueadero.contar_libres()
        ocupados = self.parqueadero.contar_ocupados()

        self.contador.config(
            text=f"Espacios libres: {libres} | Ocupados: {ocupados}"
        )

        mensaje = self.alerta.verificar_parqueadero(
            self.parqueadero.espacios
        )
        self.mensaje.config(text=mensaje)

        self.ventana.after(2000, self.actualizar)

    def limpiar_historial(self):
        self.historial.limpiar()
        self.lista.delete(0, tk.END)
