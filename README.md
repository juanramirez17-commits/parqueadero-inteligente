## PARQUEADERO INTELIGENTE

**Estudiante:** Juan Esteban Ramírez Ramírez  
**Asignatura:** Programación II  
**Grupo:** 105

---

## Introducción

El Parqueadero Inteligente es un proyecto desarrollado con el propósito de facilitar el control y la administración de los espacios disponibles en un parqueadero.

El sistema permite identificar cuándo un espacio se encuentra libre u ocupado, mostrar esta información al usuario y llevar un registro de los cambios realizados.

El proyecto lo he desarrollado por etapas. Inicialmente trabajé con una ESP32, sensores ultrasónicos y comunicación WiFi mediante MQTT. Luego implementé una versión de escritorio utilizando Python y Tkinter, con una interfaz gráfica que permite visualizar y controlar los espacios del parqueadero.

##  Objetivo general

Desarrollar un sistema de parqueadero inteligente que permita controlar los espacios disponibles, identificar su estado y presentar la información de manera organizada mediante una interfaz gráfica.

###  Objetivos específicos

- Simular la detección de vehículos mediante sensores ultrasónicos.
- Identificar los espacios libres y ocupados.
- Desarrollar una interfaz gráfica fácil de utilizar.
- Implementar un sistema de alertas según el estado del parqueadero.
- Registrar los cambios realizados en un historial.
- Organizar el programa mediante clases y módulos.
- Utilizar Git y GitHub para registrar la evolución del proyecto.

##  Tecnologías y herramientas utilizadas

| Tecnología | Función |
|---|---|
| Python | Lenguaje utilizado para desarrollar la aplicación de escritorio. |
| Tkinter | Herramienta utilizada para crear la interfaz gráfica. |
| MicroPython | Lenguaje utilizado en la programación de la ESP32. |
| ESP32 | Placa utilizada en la primera etapa del proyecto. |
| HC-SR04 | Sensores ultrasónicos para medir distancias. |
| MQTT | Protocolo utilizado para la comunicación de datos. |
| WiFi | Conexión de la ESP32 a una red inalámbrica. |
| Wokwi | Plataforma utilizada para simular el circuito electrónico. |
| Git | Herramienta para controlar las versiones del proyecto. |
| GitHub | Plataforma para almacenar y compartir el código. |

##  Evolución del proyecto

El desarrollo se realizó en diferentes etapas:

###  Primera etapa: desarrollo del firmware

Se trabajó con una ESP32 y tres sensores ultrasónicos HC-SR04. Estos sensores permiten medir la distancia y detectar la presencia de vehículos en los espacios del parqueadero.

También se implementó la conexión WiFi y la comunicación MQTT para enviar información del sistema.

###  Segunda etapa: desarrollo de la interfaz gráfica

Se desarrolló una aplicación de escritorio con Python y Tkinter. Esta permite visualizar los tres espacios del parqueadero, cambiar sus estados, consultar los espacios disponibles y registrar los eventos.

###  Tercera etapa: organización por módulos y clases

El programa se organizó en diferentes archivos y clases para separar las responsabilidades. Esto permite que el código sea más fácil de entender, modificar y mantener.

##  Organización de los archivos

El proyecto está dividido en diferentes carpetas y archivos para mantener el código organizado.

### Función de cada archivo

- **main.py:** es el archivo principal. Crea los objetos, conecta los módulos e inicia la aplicación.
- **interfaz.py:** contiene la clase que construye la ventana, los botones, los textos y los elementos gráficos.
- **sensores.py:** contiene la clase Sensor, encargada de manejar las distancias de los sensores.
- **espacios.py:** contiene las clases Espacio y Parqueadero, encargadas de controlar los estados y contar los espacios disponibles.
- **historial.py:** contiene la clase Historial, que guarda los eventos con su hora correspondiente.
- **alertas.py:** contiene la clase Alerta, que verifica el estado general del parqueadero.
- **firmware/:** almacena los archivos correspondientes a la programación de la ESP32.
- **docs/:** almacena la documentación y las evidencias del proyecto.

##  Funcionamiento de la interfaz gráfica

La aplicación cuenta con una ventana principal desarrollada con Tkinter. Su funcionamiento se divide en las siguientes secciones:

###  Título principal

Muestra el nombre del sistema: Parqueadero Inteligente.

###  Espacios de parqueadero

Se muestran tres espacios. Cada uno indica si está libre u ocupado.

- **Color verde:** espacio libre.
- **Color rojo:** espacio ocupado.

Cada espacio cuenta con un botón llamado "Cambiar estado", que permite simular la entrada o salida de un vehículo.

###  Contador de espacios

Muestra la cantidad de espacios libres y ocupados en el parqueadero.

###  Sistema de alertas

Presenta mensajes dependiendo de la situación del parqueadero:

- Todos los espacios están libres.
- Hay espacios disponibles.
- Alerta: parqueadero lleno.

###  Historial de eventos

Registra los cambios realizados en los espacios y muestra la hora en la que ocurrió cada evento.

También cuenta con un botón para limpiar el historial.

## Lógica de funcionamiento del programa

El programa comienza ejecutando `main.py`, donde se crean tres sensores y tres espacios de parqueadero.

Después se crean los objetos encargados del historial y las alertas. Estos elementos se envían a la clase Interfaz para construir la ventana gráfica.

Cuando el usuario presiona el botón de un espacio, se modifica la distancia del sensor simulado. El sistema interpreta esa distancia para determinar si el espacio está libre u ocupado.

Posteriormente, actualiza la información de la ventana, modifica el contador, verifica las alertas y registra el cambio en el historial.

La interfaz también actualiza la información automáticamente cada dos segundos.

##  Cómo ejecutar el programa

Para iniciar la aplicación de escritorio se deben seguir estos pasos:

1. Tener Python instalado en el computador.
2. Abrir la carpeta principal del proyecto.
3. Abrir una terminal en esa ubicación.
4. Ejecutar el siguiente comando:

```bash
python main.py
```

5. Esperar a que aparezca la ventana del Parqueadero Inteligente.

## Uso de la aplicación

1. Ejecutar el programa.
2. Observar el estado de los tres espacios.
3. Presionar "Cambiar estado" para simular la entrada o salida de un vehículo.
4. Revisar cómo cambia el color y el estado del espacio.
5. Consultar el contador de espacios libres y ocupados.
6. Revisar los mensajes de alerta.
7. Consultar los eventos registrados en el historial.
8. Utilizar "Limpiar historial" para borrar los registros mostrados.

## Control de versiones con Git y GitHub

Durante el desarrollo se utiliza Git para registrar los cambios realizados en el código.

Cada mejora, corrección o modificación importante se puede guardar mediante un commit. De esta manera, se conserva un historial del desarrollo y se puede observar cómo ha evolucionado el proyecto.

El repositorio permite consultar los archivos y los avances realizados durante las diferentes etapas.