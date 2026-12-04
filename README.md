# PARQUEADERO INTELIGENTE

**Estudiante:** Juan Esteban Ramírez Ramírez  
**Asignatura:** Programación II  
**Grupo:** 105

---

## Introducción

El proyecto Parqueadero Inteligente consiste en desarrollar un sistema que permita controlar y visualizar los espacios disponibles de un parqueadero, identificando cuándo un espacio se encuentra libre u ocupado.

El proyecto se ha desarrollado por diferentes etapas durante los parciales de Programación II. Inicialmente se trabajó con una ESP32, sensores ultrasónicos HC-SR04 y comunicación WiFi mediante MQTT. Posteriormente, en el Parcial III, se desarrolló una aplicación de escritorio utilizando Python y Tkinter para representar el funcionamiento del parqueadero.

En esta nueva etapa se realizaron mejoras en la organización del código mediante clases y módulos, además de integrar la interfaz gráfica con la ESP32 mediante comunicación MQTT.

El objetivo es tener un sistema organizado, funcional y fácil de utilizar, que permita visualizar los estados de los espacios, mostrar alertas y registrar los eventos.

## Objetivo general

Desarrollar un sistema de parqueadero inteligente que permita controlar los espacios disponibles, identificar su estado y presentar la información mediante una interfaz gráfica.

## Objetivos específicos

- Simular la detección de vehículos mediante sensores ultrasónicos.
- Identificar los espacios libres y ocupados.
- Desarrollar una interfaz gráfica utilizando Tkinter.
- Implementar un sistema de alertas.
- Registrar los cambios realizados en un historial.
- Organizar el programa mediante clases y módulos.
- Implementar la comunicación entre Python y la ESP32 mediante MQTT.
- Utilizar Git y GitHub para registrar la evolución del proyecto.

## Tecnologías y herramientas utilizadas

| Tecnología | Función |
|---|---|
| Python | Desarrollo de la aplicación de escritorio. |
| Tkinter | Creación de la interfaz gráfica. |
| MicroPython | Programación de la ESP32. |
| ESP32 | Placa utilizada para el control del sistema. |
| HC-SR04 | Sensores ultrasónicos para medir distancias. |
| MQTT | Comunicación entre la ESP32 y Python. |
| WiFi | Conexión inalámbrica de la ESP32. |
| Wokwi | Simulación del circuito electrónico. |
| Git | Control de versiones. |
| GitHub | Almacenamiento del proyecto. |
| Paho MQTT | Biblioteca utilizada para la comunicación MQTT en Python. |

## Evolución del proyecto

El proyecto se desarrolló mediante diferentes etapas, realizando mejoras y correcciones durante cada parcial.

### Primera etapa: Parcial II - Desarrollo del firmware

En esta etapa se trabajó con una ESP32 y tres sensores ultrasónicos HC-SR04.

Los sensores permiten medir la distancia y detectar la presencia de vehículos en los espacios del parqueadero.

También se implementó la conexión WiFi y la comunicación MQTT para enviar la información del sistema.

Se utilizó Wokwi para realizar la simulación del circuito y comprobar el funcionamiento de los componentes.

### Segunda etapa: Parcial III - Desarrollo de la interfaz gráfica

En esta etapa se desarrolló una aplicación de escritorio utilizando Python y Tkinter.

La interfaz permitía representar el funcionamiento de los espacios del parqueadero mediante estados de LIBRE y OCUPADO.

Se implementaron las siguientes funciones:

- Visualización de los espacios.
- Identificación de espacios libres y ocupados.
- Contador de espacios disponibles.
- Sistema de alertas.
- Historial de eventos.
- Registro de la hora de los cambios.
- Botón para limpiar el historial.

También se trabajó con clases para organizar el código y separar las funciones del programa.

### Tercera etapa: Mejoras e integración del sistema

En esta etapa se realizaron mejoras a la aplicación anterior.

Se organizó el código en diferentes archivos y clases, separando las responsabilidades de los sensores, los espacios, las alertas, el historial y la interfaz gráfica.

Además, se integró la comunicación MQTT para recibir los datos enviados por la ESP32.

Actualmente, al cambiar la distancia de los sensores en Wokwi, la información se envía mediante MQTT y la interfaz gráfica actualiza el estado correspondiente del espacio.

Esta integración permite comprobar la comunicación entre la simulación electrónica y la aplicación de escritorio.

## Organización de los archivos

El proyecto está organizado en carpetas y archivos para facilitar su comprensión, mantenimiento y modificación.

### Archivos principales

- **main.py:** es el archivo principal. Se encarga de crear los objetos, conectar las clases e iniciar la aplicación.
- **conexion_mqtt.py:** contiene la clase ConexionMQTT, encargada de establecer la conexión con el servidor MQTT, recibir los mensajes y enviar comandos a la ESP32.

### Carpeta modelo

- **sensores.py:** contiene la clase Sensor, encargada de almacenar y consultar los datos recibidos de los sensores.
- **espacios.py:** contiene las clases Espacio y Parqueadero, encargadas de administrar los espacios y contar los que están libres u ocupados.
- **alertas.py:** contiene la clase Alerta, encargada de verificar el estado general del parqueadero y mostrar los mensajes correspondientes.
- **historial.py:** contiene la clase Historial, encargada de registrar los eventos con su hora correspondiente.

### Carpeta interfaz

- **interfaz.py:** contiene la clase Interfaz, encargada de crear la ventana gráfica, mostrar los espacios, actualizar la información, presentar las alertas y administrar el historial.

### Otras carpetas

- **firmware/:** contiene los archivos utilizados para programar la ESP32.
- **docs/:** contiene la documentación y las evidencias del proyecto.

## Funcionamiento de la interfaz gráfica

La aplicación cuenta con una ventana principal desarrollada con Tkinter.

### Título principal

Muestra el nombre del sistema: PARQUEADERO INTELIGENTE.

### Estado de conexión MQTT

Permite observar si la aplicación está conectada o desconectada del servidor MQTT.

Cuando la conexión está activa, aparece el mensaje de conexión en color verde.

### Espacios de parqueadero

La interfaz muestra los tres espacios disponibles.

Cada espacio presenta su número, estado y distancia recibida del sensor.

- **Color verde:** espacio libre.
- **Color rojo:** espacio ocupado.
- **Color gris:** espacio sin lectura.

### Botón Solicitar actualización

Permite enviar un comando mediante MQTT para solicitar una nueva actualización de los datos de la ESP32.

### Contador de espacios

Muestra la cantidad de espacios libres y ocupados.

### Sistema de alertas

Presenta mensajes dependiendo de la situación del parqueadero:

- Esperando información de los sensores.
- Todos los espacios están libres.
- Hay espacios disponibles.
- Alerta: parqueadero lleno.

### Historial de eventos

Registra los cambios de estado de los espacios y muestra la hora en la que ocurrió cada evento.

También cuenta con un botón para limpiar el historial.

## Organización mediante clases

Una de las mejoras realizadas fue organizar el programa mediante programación orientada a objetos.

Cada clase tiene una responsabilidad diferente:

- **Sensor:** almacena la distancia y el estado recibido.
- **Espacio:** representa cada espacio del parqueadero.
- **Parqueadero:** administra los espacios y realiza los conteos.
- **Alerta:** verifica las condiciones del parqueadero.
- **Historial:** registra los eventos.
- **Interfaz:** administra los elementos gráficos.
- **ConexionMQTT:** permite la comunicación con la ESP32.

Esta organización permite que el código sea más fácil de comprender y modificar, evitando tener todas las funciones dentro de un solo archivo.

## Comunicación MQTT

La comunicación MQTT permite intercambiar información entre la ESP32 y la aplicación de escritorio.

La ESP32 envía los datos de los sensores mediante diferentes temas MQTT.

Python recibe los mensajes, los procesa y actualiza la información correspondiente en la interfaz gráfica.

También se implementó el envío de comandos desde la aplicación hacia la ESP32.

De esta manera, los dos componentes pueden intercambiar información.

## Lógica de funcionamiento del programa

El programa comienza ejecutando el archivo `main.py`.

Primero se crean los tres sensores y los tres espacios del parqueadero.

Después se crean los objetos encargados del historial y las alertas.

Posteriormente se establece la conexión con el servidor MQTT y se inicia la interfaz gráfica.

La aplicación recibe los datos enviados por la ESP32 y actualiza los estados de los espacios.

La interfaz realiza una actualización automática cada segundo, mostrando los estados, las distancias, el contador y los mensajes de alerta.

Cuando se detecta un cambio de estado, el sistema registra el evento en el historial con su respectiva hora.

## Cómo ejecutar el programa

Para iniciar la aplicación se deben seguir estos pasos:

1. Tener Python instalado en el computador.
2. Abrir la carpeta principal del proyecto en Visual Studio Code.
3. Abrir una terminal en la carpeta del proyecto.
4. Instalar la biblioteca necesaria para MQTT si todavía no está instalada:

```bash
pip install paho-mqtt
```

5. Ejecutar el programa:

```bash
python main.py
```

6. Esperar a que aparezca la ventana del Parqueadero Inteligente.
7. Comprobar que la conexión MQTT esté activa y que la ESP32 esté enviando información.

## Uso de la aplicación

1. Ejecutar el programa desde `main.py`.
2. Iniciar la simulación de la ESP32 en Wokwi.
3. Comprobar la conexión MQTT.
4. Observar el estado de los tres espacios.
5. Cambiar la distancia de los sensores en Wokwi.
6. Observar cómo cambia el estado entre LIBRE y OCUPADO en la interfaz.
7. Consultar el contador de espacios disponibles y ocupados.
8. Revisar los mensajes del sistema de alertas.
9. Consultar los eventos registrados en el historial.
10. Utilizar el botón Limpiar historial para borrar los registros mostrados.

## Control de versiones con Git y GitHub

Durante el desarrollo del proyecto se utiliza Git para registrar los cambios realizados en el código.

Cada mejora, corrección o modificación importante se puede guardar mediante un commit.

GitHub permite almacenar el proyecto y consultar los archivos correspondientes a las diferentes etapas de desarrollo.

Esto permite mostrar la evolución del trabajo desde el firmware de la ESP32 hasta la integración con la interfaz gráfica.

## Conclusión

El desarrollo del Parqueadero Inteligente permitió aplicar los conocimientos adquiridos durante los diferentes parciales de Programación II.

A través del proyecto se trabajó con Python, programación orientada a objetos, interfaces gráficas, sensores ultrasónicos y comunicación MQTT.

También se realizaron mejoras en la organización del código, separando las responsabilidades mediante clases y módulos.

Finalmente, se logró integrar la simulación de la ESP32 con la aplicación de escritorio, permitiendo visualizar los cambios de estado de los espacios del parqueadero en tiempo real.

Este proyecto representa el proceso de aprendizaje y evolución realizado durante la asignatura.s