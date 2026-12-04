# DOCUMENTO TÉCNICO
# PARQUEADERO INTELIGENTE

**Proyecto:** Parqueadero Inteligente  
**Lenguaje de programación:** Python  
**Biblioteca gráfica:** Tkinter  
**Entorno de desarrollo:** Visual Studio Code  
**Autor:** Juan Esteban Ramírez  
**Asignatura:** Programación II  

---

## INTRODUCCIÓN

El proyecto llamado Parqueadero Inteligente consiste en el desarrollo de una aplicación de escritorio creada en Python, cuya finalidad es simular el funcionamiento de un sistema de control de espacios de estacionamiento.
Este programa permite administrar tres espacios de parqueadero, mostrando en una interfaz gráfica si cada uno se encuentra libre u ocupado. Para representar el funcionamiento de los sensores ultrasónicos, se utiliza una simulación de distancias que permite cambiar el estado de cada espacio mediante un botón.
La aplicación fue desarrollada utilizando la biblioteca Tkinter, que permite crear ventanas, botones, etiquetas, listas y otros elementos gráficos para que el usuario pueda interactuar con el sistema de una manera sencilla.El proyecto está organizado mediante programación modular y orientada a objetos. Esto significa que las diferentes responsabilidades del programa están separadas en archivos y clases. Por ejemplo, existe una clase encargada de representar los sensores, otra para controlar los espacios, otra para administrar el historial de eventos y otra para generar las alertas del parqueadero.Esta organización permite que el código sea más ordenado, fácil de comprender, mantener y ampliar. También facilita identificar los errores y realizar modificaciones sin tener que cambiar todo el programa.La interfaz se actualiza automáticamente cada dos segundos para consultar los estados de los espacios, actualizar los contadores y comprobar si el parqueadero está lleno o si todos sus espacios se encuentran libres.
Es importante aclarar que, en esta versión de la interfaz gráfica, los sensores funcionan mediante una simulación de distancias. El sistema también conserva una carpeta independiente con el firmware desarrollado para ESP32 y la comunicación MQTT, correspondiente a la evolución anterior del proyecto. En esta versión, la interfaz de escritorio todavía no recibe directamente los datos de ese firmware.

---

## OBJETIVOS

### Objetivo general

Desarrollar una aplicación de escritorio en Python que permita simular y controlar el estado de tres espacios de un parqueadero, mediante una interfaz gráfica que muestre la disponibilidad de cada espacio, permita registrar los cambios realizados, genere alertas y facilite la visualización de la información.

### Objetivos específicos

- Diseñar una interfaz gráfica utilizando la biblioteca Tkinter, con elementos que permitan visualizar y controlar los espacios del parqueadero.
- Implementar clases para representar los sensores, los espacios de estacionamiento, el parqueadero, el historial de eventos y las alertas.
- Simular el funcionamiento de los sensores mediante valores de distancia que representen la presencia o ausencia de un vehículo.
- Establecer una condición para determinar cuándo un espacio se encuentra libre u ocupado.
- Mostrar visualmente el estado de cada espacio mediante textos y colores.
- Implementar contadores que indiquen la cantidad de espacios libres y ocupados.
- Crear un sistema de historial que registre los cambios de estado junto con la hora en que ocurren.
- Incorporar alertas que informen cuando el parqueadero está lleno, cuando todos sus espacios están libres o cuando todavía hay espacios disponibles.
- Permitir que el usuario limpie el historial de eventos desde la interfaz gráfica.
- Organizar el código en diferentes módulos y clases para facilitar su mantenimiento y futuras mejoras.

---

## DESCRIPCIÓN GENERAL DEL PROYECTO

El sistema está diseñado para representar el funcionamiento básico de un parqueadero compuesto por tres espacios de estacionamiento. Cada espacio tiene asociado un sensor simulado que proporciona una distancia. Esta distancia es utilizada para determinar si existe un vehículo en el espacio.

### Funcionamiento de los sensores

El funcionamiento se basa en la siguiente condición:

- Si la distancia es menor o igual a 20 centímetros, el espacio se considera **OCUPADO**.
- Si la distancia es mayor a 20 centímetros, el espacio se considera **LIBRE**.

Inicialmente, los tres sensores tienen una distancia de 80 centímetros, por lo que todos los espacios comienzan en estado libre.

Cuando el usuario presiona el botón **Cambiar estado**, el programa modifica la distancia del sensor correspondiente:

- Si estaba en 80 centímetros, cambia a 10 centímetros y el espacio pasa a estar ocupado.
- Si estaba en 10 centímetros, vuelve a 80 centímetros y el espacio queda libre.

Cada vez que se realiza un cambio, el programa registra un evento con la hora correspondiente y actualiza la información mostrada en la ventana.

### Secciones principales de la aplicación

La aplicación cuenta con diferentes secciones que trabajan de manera conjunta:

- **Título principal:** identifica el sistema como Parqueadero Inteligente.
- **Control de espacios:** muestra los tres espacios y permite cambiar su estado.
- **Contador de disponibilidad:** indica cuántos espacios están libres y cuántos están ocupados.
- **Sección de alertas:** presenta mensajes de acuerdo con la situación del parqueadero.
- **Historial de eventos:** registra los cambios realizados y la hora en que ocurrieron.
- **Botón para limpiar historial:** permite eliminar los eventos registrados en la lista.

Todas estas funciones se encuentran conectadas mediante las clases y módulos del proyecto, permitiendo que los cambios realizados por el usuario se reflejen en la interfaz gráfica.

---

## TECNOLOGÍAS Y HERRAMIENTAS UTILIZADAS

Para desarrollar el proyecto Parqueadero Inteligente se utilizaron diferentes herramientas y tecnologías que permitieron construir el sistema, programar su funcionamiento y organizar el código.

### Python

Python es el lenguaje de programación utilizado para desarrollar la aplicación de escritorio. Se encarga de controlar la lógica del programa, administrar los espacios, procesar los estados de los sensores simulados y registrar los eventos. También permite organizar el proyecto mediante clases y módulos, facilitando la separación de las diferentes funciones del sistema.

### Tkinter

Tkinter es una biblioteca de Python que permite crear interfaces gráficas. En este proyecto se utiliza para construir la ventana principal y sus diferentes elementos, como botones, etiquetas, contadores y listas. Gracias a Tkinter, el usuario puede interactuar con el parqueadero sin necesidad de escribir instrucciones directamente en la consola.

### Visual Studio Code

Es el entorno de desarrollo utilizado para escribir, editar y organizar los archivos del proyecto. Permite trabajar con los diferentes módulos de Python y ejecutar el programa para comprobar su funcionamiento.

### Git y GitHub

Git se utiliza para llevar un control de las modificaciones realizadas durante el desarrollo del proyecto. Cada cambio importante puede guardarse mediante un commit.
GitHub permite almacenar el código en un repositorio en línea, compartir el proyecto y mostrar su evolución mediante el historial de cambios.

### ESP32 y sensores ultrasónicos HC-SR04

En la primera etapa del proyecto se utilizó un ESP32 junto con tres sensores ultrasónicos HC-SR04 para representar la detección de vehículos en los espacios del parqueadero.
Los sensores permiten medir distancias mediante ondas ultrasónicas. Esta información se utiliza para determinar si un espacio está ocupado o libre.

### Wokwi

Wokwi es una plataforma de simulación electrónica utilizada en la primera etapa del proyecto. Permitió representar el circuito con el ESP32 y los sensores ultrasónicos sin necesidad de contar físicamente con todos los componentes.

### WiFi y MQTT

En la primera etapa también se trabajó con conexión WiFi y comunicación MQTT. Estas tecnologías permiten conectar dispositivos a una red y transmitir información entre ellos.
En la versión actual de escritorio, la interfaz funciona con sensores simulados y todavía no recibe directamente los datos del ESP32 mediante MQTT.

---

## ESTRUCTURA DE CARPETAS Y ARCHIVOS

El proyecto Parqueadero Inteligente está organizado en diferentes carpetas y archivos para separar las funciones del sistema. Esta organización permite mantener el código ordenado, facilitar su comprensión y realizar modificaciones sin tener todo el programa en un solo archivo.

### Archivo principal: `main.py`

Es el archivo encargado de iniciar la aplicación. Desde aquí se crean los tres sensores simulados, los espacios del parqueadero, el historial y el sistema de alertas.
También se crea la ventana principal y se conectan los diferentes módulos para que trabajen juntos.

### Carpeta `modelo`

Contiene las clases encargadas de controlar la lógica y los datos del parqueadero.

- **`sensores.py`:** contiene la clase Sensor, encargada de simular las distancias de los sensores.
- **`espacios.py`:** contiene las clases Espacio y Parqueadero. Permite determinar si los espacios están libres u ocupados y realizar los respectivos conteos.
- **`historial.py`:** registra los eventos del sistema junto con la hora en que ocurren.
- **`alertas.py`:** verifica el estado general del parqueadero y muestra mensajes según la cantidad de espacios ocupados.

### Carpeta `interfaz`

Contiene el archivo `interfaz.py`, donde se encuentra la clase Interfaz.
Este módulo construye la ventana gráfica utilizando Tkinter. También permite cambiar el estado de los espacios, visualizar los contadores, consultar el historial y limpiar los eventos registrados.

### Carpeta `firmware`

Contiene los archivos correspondientes a la primera etapa del proyecto, desarrollada para el ESP32.

- **`config.py`:** almacena la configuración de los pines y componentes.
- **`main.py`:** coordina el funcionamiento del programa en el ESP32.
- **`sensores.py`:** controla la lectura de los sensores ultrasónicos.
- **`wifi.py`:** permite realizar la conexión a una red WiFi.
- **`mqtt.py`:** gestiona la conexión y el envío de información mediante MQTT.
- **`diagram.json`:** contiene la representación del circuito utilizado en la simulación.

### Carpeta `docs`

Contiene la documentación técnica del proyecto y los archivos relacionados con las evidencias y explicaciones del desarrollo.

### Archivo `README.md`

Presenta la información general del proyecto, su descripción, las tecnologías utilizadas y las indicaciones básicas para conocerlo y ejecutarlo.

---

## FUNCIONAMIENTO DEL CÓDIGO

### Archivo `main.py`

Es el archivo principal del programa. Se encarga de crear los sensores, los espacios, el historial y las alertas. También inicia la ventana gráfica y conecta todos los módulos.

### Archivo `sensores.py`

Contiene la clase Sensor, que simula las distancias de los sensores. Comienza en 80 centímetros y cambia a 10 centímetros cuando se simula un espacio ocupado.

### Archivo `espacios.py`

Contiene las clases Espacio y Parqueadero. Su función es identificar si cada espacio está libre u ocupado y contar cuántos espacios hay disponibles.

### Archivo `historial.py`

Contiene la clase Historial, que registra los cambios realizados en el parqueadero junto con la hora en que ocurren. También permite consultar y eliminar los registros.

### Archivo `alertas.py`

Contiene la clase Alerta, encargada de revisar los espacios y mostrar mensajes cuando el parqueadero está lleno, libre o tiene espacios disponibles.

### Archivo `interfaz.py`

Contiene la clase Interfaz, encargada de crear la ventana gráfica con Tkinter. Muestra los espacios, botones, contadores, alertas e historial. También permite cambiar los estados y limpiar los registros.

### Relación entre los módulos

Todos los módulos trabajan juntos. El archivo principal los conecta, los sensores simulan las distancias, los espacios determinan su estado y la interfaz muestra la información. El historial registra los cambios y las alertas informan sobre la disponibilidad del parqueadero.

---

## CÓMO UTILIZAR LA APLICACIÓN

Para utilizar el Parqueadero Inteligente se deben seguir estos pasos:

### Abrir el proyecto

Abrir la carpeta del proyecto en Visual Studio Code y verificar que se encuentren los archivos y carpetas necesarios.

### Ejecutar el programa

Abrir el archivo `main.py` y ejecutar el programa desde Visual Studio Code o desde la terminal utilizando el siguiente comando:

```bash
python main.py
```

### Consultar los espacios

Al iniciar la aplicación aparecen los tres espacios en estado **LIBRE**, porque cada sensor comienza con una distancia simulada de 80 centímetros.

### Cambiar el estado de un espacio

Presionar el botón **Cambiar estado** del espacio que se desea modificar.

El sistema cambia su estado entre LIBRE y OCUPADO. También actualiza el color de la etiqueta y los contadores.

### Consultar las alertas

Observar el mensaje que aparece debajo de los contadores para conocer la disponibilidad general del parqueadero.

### Consultar el historial

Cada vez que se cambia el estado de un espacio, aparece un nuevo registro con la hora del evento.

### Limpiar el historial

Presionar el botón **Limpiar historial** para eliminar los eventos que aparecen en la lista.

---

## PRUEBAS Y RESULTADOS

Durante las pruebas se verificó el funcionamiento de los botones, los sensores simulados, los contadores, las alertas y el historial.

### Prueba de espacios libres

Al iniciar el programa, los tres espacios aparecen como LIBRE porque sus sensores comienzan con una distancia de 80 centímetros.

El contador muestra tres espacios libres y cero ocupados.

### Prueba de ocupación

Al presionar el botón **Cambiar estado** de un espacio, su distancia cambia a 10 centímetros.

El sistema lo identifica como OCUPADO y cambia el color de su etiqueta a rojo.

### Prueba de disponibilidad

Cuando se modifican los estados de los espacios, los contadores muestran la cantidad actual de espacios libres y ocupados.

### Prueba de parqueadero lleno

Cuando los tres espacios se encuentran ocupados, el sistema muestra el mensaje **ALERTA: Parqueadero lleno**.

### Prueba del historial

Se verificó que cada cambio de estado genera un registro con la hora correspondiente.

También se comprobó que el botón **Limpiar historial** elimina los registros de la lista.

---

## EVOLUCIÓN Y MEJORAS DEL PROYECTO

El proyecto Parqueadero Inteligente ha pasado por diferentes etapas de desarrollo.

### Primera etapa: Sistema con ESP32

Se trabajó con un ESP32, sensores ultrasónicos HC-SR04, conexión WiFi y comunicación MQTT. Para realizar las pruebas se utilizó el simulador Wokwi.

### Segunda etapa: Aplicación de escritorio

Posteriormente, se desarrolló una aplicación en Python utilizando Tkinter, con el objetivo de representar el funcionamiento del parqueadero mediante una interfaz gráfica.

### Organización y mejoras

Durante el desarrollo se organizó el código mediante clases y módulos independientes, separando la interfaz gráfica, los sensores simulados, los espacios, el historial y las alertas.

También se agregaron las siguientes funciones:

- Contadores de espacios libres y ocupados.
- Mensajes de alerta.
- Registro de eventos con la hora.
- Opción para limpiar el historial.

Estas mejoras permiten que el proyecto sea más organizado, fácil de comprender y preparado para futuras modificaciones.

---

## CONCLUSIONES

El desarrollo del proyecto Parqueadero Inteligente permitió aplicar conocimientos de Python, creación de interfaces gráficas y programación orientada a objetos. Se construyó una aplicación que simula el control de tres espacios de estacionamiento, mostrando su estado, la disponibilidad y el historial de los cambios realizados.
La organización del código mediante clases y módulos permitió separar las funciones del programa y facilitar su mantenimiento.
Además, el proyecto permitió comprender cómo se puede representar mediante software un sistema que, en una aplicación real, podría utilizar sensores físicos para detectar vehículos.

### Mejora futura

Como mejora futura, se podría conectar la aplicación de escritorio con el ESP32 para recibir directamente los datos de los sensores mediante comunicación MQTT, reemplazando las distancias simuladas por datos reales.