# DOCUMENTO TÉCNICO
# PARQUEADERO INTELIGENTE – PARCIAL III

**Asignatura:** Programación II  
**Lenguaje de programación:** Python  
**Biblioteca gráfica:** Tkinter  
**Entorno de desarrollo:** Visual Studio Code  
**Proyecto:** Parqueadero Inteligente

# Introducción

El proyecto Parqueadero Inteligente consiste en desarrollar un programa que permita simular el funcionamiento de un parqueadero y mostrar qué espacios se encuentran libres y cuáles están ocupados.

Para esta parte del proyecto se utilizó Python y la biblioteca Tkinter, con la que se creó una ventana donde se puede observar el estado de cada espacio, cambiar su ocupación, consultar cuántos lugares están disponibles y revisar los movimientos realizados.

El programa se organizó en diferentes archivos para que el código no quedara todo junto. Cada archivo tiene una función dentro del sistema. Por ejemplo, uno se encarga de los sensores, otro de los espacios, otro del historial y otro de la ventana gráfica.

En esta versión se trabaja con tres espacios. Cada uno tiene un sensor simulado que maneja dos distancias: 80 centímetros cuando está libre y 10 centímetros cuando está ocupado. El sistema utiliza estos valores para actualizar la información que aparece en pantalla.

# Organización del proyecto

El proyecto está dividido en los siguientes archivos:

- `main.py`: se encarga de iniciar el programa y conectar las clases.
- `sensores.py`: contiene el funcionamiento de los sensores simulados.
- `espacios.py`: permite controlar los espacios y conocer su estado.
- `historial.py`: guarda los eventos que ocurren.
- `alertas.py`: revisa la ocupación y genera los mensajes correspondientes.
- `interfaz.py`: contiene los elementos gráficos que utiliza el usuario.

Esta organización permite trabajar cada parte por separado. Si se necesita modificar el funcionamiento de los sensores, por ejemplo, se puede hacer directamente en `sensores.py` sin tener que modificar toda la interfaz.

# Funcionamiento de los sensores

El archivo `sensores.py` contiene la clase `Sensor`. Esta parte del programa representa los sensores que se utilizan para detectar si hay un vehículo en un espacio del parqueadero.

El código comienza creando la clase:

`class Sensor:`

Aquí se establece el nombre de la clase que se va a utilizar para crear los sensores. En el programa se crea un sensor para cada espacio, por eso se necesita que todos tengan el mismo funcionamiento.

Dentro de la clase se encuentra:

`def __init__(self, numero):`

Esta parte se utiliza cuando se crea un sensor. Recibe un número que permite identificarlo. Por ejemplo, el sensor 1 corresponde al primer espacio y el sensor 2 al segundo.

Después se encuentran las instrucciones:

`self.numero = numero`

`self.distancia = 80`

La primera guarda el número que recibe el sensor. La segunda establece una distancia inicial de 80 centímetros. Se utiliza este valor porque al iniciar el programa todos los espacios aparecen libres.

Más adelante se encuentra:

`def leer_distancia(self):`

Esta función permite consultar la distancia que tiene guardada el sensor. Dentro de ella se utiliza `return self.distancia`, que devuelve el valor para que otra clase pueda utilizarlo. Esto es importante porque la clase `Espacio` necesita consultar la distancia para saber si debe mostrar el lugar como libre u ocupado.

También se encuentra:

`def cambiar_distancia(self):`

Esta función permite simular la entrada y salida de un vehículo. Para hacerlo utiliza una condición `if`.

Cuando la distancia es mayor a 20 centímetros, el programa la cambia a 10. Esto representa que un vehículo ingresó al parqueadero. Si la distancia ya es de 10 centímetros, se ejecuta la parte del `else` y vuelve a cambiar a 80 centímetros, simulando que el vehículo salió.

De esta manera, el sensor puede alternar entre los dos estados sin necesidad de conectar un dispositivo físico. Es una simulación que permite comprobar el funcionamiento del programa.

# Control de los espacios del parqueadero

En el archivo `espacios.py` se encuentran las clases `Espacio` y `Parqueadero`. Las dos trabajan juntas para controlar los lugares disponibles.

Primero aparece:

`class Espacio:`

Esta clase representa un espacio individual del parqueadero. Cada objeto creado con ella tiene un número, un sensor relacionado y una variable que indica si está ocupado.

En su inicialización se encuentra:

`def __init__(self, numero, sensor):`

Esta parte recibe el número del espacio y el sensor que le corresponde. Después se guardan esos datos mediante `self.numero = numero` y `self.sensor = sensor`.

También se utiliza `self.ocupado = False`. Esto significa que cuando se crea el espacio, inicialmente aparece como libre.

Dentro de esta clase se encuentra:

`def actualizar_estado(self):`

Esta función consulta la distancia del sensor mediante `self.sensor.leer_distancia()`. El resultado se guarda en la variable `distancia`.

Después se utiliza la condición `distancia <= 20`. Si se cumple, significa que el sensor detecta una distancia de 20 centímetros o menos y el espacio se considera ocupado. Si no se cumple, queda libre.

El resultado se guarda en `self.ocupado` y luego se devuelve con `return self.ocupado`. Así, las otras partes del programa pueden conocer el estado actualizado del espacio.

También aparece:

`def cambiar_estado(self):`

Esta función se utiliza cuando el usuario quiere cambiar la ocupación de un espacio. Primero llama a `self.sensor.cambiar_distancia()` para modificar la distancia y después utiliza `self.actualizar_estado()` para comprobar cómo quedó el espacio.

La segunda clase del archivo es:

`class Parqueadero:`

Esta clase permite administrar todos los espacios desde un solo lugar. En su inicialización recibe una lista llamada `espacios`, que contiene los objetos creados anteriormente.

La instrucción `self.espacios = espacios` guarda esa lista para que se pueda utilizar en los demás procesos.

Para contar los espacios libres se utiliza:

`def contar_libres(self):`

Aquí se recorre la lista de espacios y se revisa el estado de cada uno. La instrucción `sum()` permite sumar los resultados que cumplen la condición. Se utiliza `not` porque en este caso se quieren contar los espacios cuyo estado no sea ocupado.

Para contar los espacios ocupados se utiliza:

`def contar_ocupados(self):`

Esta función realiza un proceso parecido, pero cuenta los espacios cuyo estado es verdadero. De esta manera, el programa puede mostrar cuántos lugares están libres y cuántos están ocupados sin tener que hacer el conteo manualmente.

# Registro de los movimientos

El archivo `historial.py` se utiliza para guardar los eventos que ocurren durante el funcionamiento del parqueadero. Por ejemplo, cuando un vehículo ingresa o sale de un espacio, se puede registrar el movimiento con su hora.

Al comienzo aparece:

`from datetime import datetime`

Esta instrucción permite utilizar la fecha y la hora del computador. En este proyecto se necesita para registrar el momento en que ocurre cada evento.

Después se crea:

`class Historial:`

Esta clase se encarga de manejar los registros. Cuando se inicia, utiliza una lista vacía llamada `eventos`. Allí se van guardando los movimientos que ocurren.

La instrucción `self.eventos = []` es importante porque permite almacenar varios registros sin tener que crear una variable diferente para cada uno.

Luego aparece:

`def agregar_evento(self, mensaje):`

Esta función recibe un mensaje que explica lo que ocurrió. Primero obtiene la hora actual utilizando `datetime.now().strftime("%H:%M:%S")`. El formato permite mostrar la hora, los minutos y los segundos.

Después se crea la variable `evento`, que une la hora con el mensaje recibido. Por ejemplo, puede quedar un registro como `10:30:15 - Espacio 1 ocupado`.

Con `self.eventos.append(evento)` se agrega ese registro a la lista. Finalmente, `return evento` devuelve el texto para que también pueda mostrarse en la ventana.

Más adelante se encuentra:

`def obtener_eventos(self):`

Esta función devuelve la lista completa de eventos utilizando `return self.eventos`. Así se puede consultar la información que se ha guardado.

Por último aparece:

`def limpiar(self):`

Esta parte se utiliza cuando se necesita borrar los registros almacenados. Para hacerlo se utiliza `self.eventos.clear()`, que elimina los elementos de la lista y la deja vacía para comenzar a guardar nuevos movimientos.

# Mensajes de alerta

El archivo `alertas.py` contiene la clase `Alerta`. Su función es revisar cuántos espacios están ocupados y determinar qué mensaje debe mostrar el programa.

El código comienza con:

`class Alerta:`

Esta clase reúne la parte encargada de comprobar la situación del parqueadero.

Dentro de ella aparece:

`def verificar_parqueadero(self, espacios):`

Esta función recibe la lista de espacios que administra la clase `Parqueadero`.

Para conocer la cantidad de lugares ocupados se utiliza `sum()`, junto con un recorrido de los espacios. En cada uno se llama a `espacio.actualizar_estado()`. Si el resultado es verdadero, ese espacio se cuenta como ocupado.

Después se realizan tres comprobaciones.

La primera utiliza `if ocupados == len(espacios)`. Esto significa que el número de espacios ocupados es igual al total de espacios existentes. Cuando sucede, el programa devuelve el mensaje `ALERTA: Parqueadero lleno`.

La segunda condición comprueba si `ocupados == 0`. Si no hay ningún espacio ocupado, devuelve el mensaje `Todos los espacios estan libres`.

Si ninguna de las dos condiciones anteriores se cumple, significa que hay algunos espacios ocupados y otros disponibles. Por eso se utiliza `return "Hay espacios disponibles"`.

Esta clase permite que el mensaje cambie dependiendo de la situación del parqueadero, sin tener que escribir las condiciones directamente en todos los elementos de la interfaz.

# Diseño de la ventana – interfaz.py

El archivo `interfaz.py` es una de las partes principales del proyecto porque contiene lo que aparece en la pantalla. Para crear la ventana y sus elementos se utiliza Tkinter.

Al principio se encuentra:

`import tkinter as tk`

Esta instrucción importa la biblioteca Tkinter y permite utilizarla con el nombre abreviado `tk`. Gracias a esto se pueden crear etiquetas, botones, marcos y listas.

Después se define:

`class Interfaz:`

Esta clase reúne los elementos gráficos y las acciones que puede realizar el usuario.

En la inicialización aparece:

`def __init__(self, ventana, parqueadero, historial, alerta):`

Esta parte recibe la ventana principal y los objetos que se necesitan para que la interfaz funcione. Estos son el parqueadero, el historial y las alertas.

Las siguientes instrucciones guardan esos objetos:

`self.ventana = ventana`

`self.parqueadero = parqueadero`

`self.historial = historial`

`self.alerta = alerta`

Esto permite que las diferentes funciones de la clase puedan utilizar la misma información.

Después se configura la ventana con las instrucciones `self.ventana.title("Parqueadero Inteligente")`, `self.ventana.geometry("700x550")` y `self.ventana.configure(bg="#eeeeee")`.

Con ellas se establece el título, el tamaño de 700 por 550 píxeles y el color de fondo.

Luego se llaman dos funciones: `self.crear_elementos()` y `self.actualizar()`. La primera construye los elementos gráficos y la segunda muestra los estados iniciales del parqueadero.

## Elementos que aparecen en pantalla

La función `crear_elementos(self)` reúne los componentes que se muestran en la ventana.

Primero se crea una etiqueta con `tk.Label()`. Esta etiqueta muestra el título PARQUEADERO INTELIGENTE. Se configura el tamaño de la letra, el tipo de fuente y el color de fondo.

Para organizar los espacios se utiliza:

`self.etiquetas = []`

Esta lista sirve para guardar las etiquetas que mostrarán el estado de cada lugar.

Después aparece un ciclo `for` que recorre los espacios del parqueadero. Esto permite crear los elementos gráficos automáticamente para cada espacio, sin repetir el mismo código tres veces.

Dentro del ciclo se utiliza `tk.Frame()` para crear un marco. Cada marco representa visualmente un espacio y permite organizar los elementos que se encuentran dentro de él.

También se crea una etiqueta con `tk.Label()`, donde se mostrará si el espacio está libre u ocupado. La etiqueta se agrega a la lista mediante `self.etiquetas.append(etiqueta)`.

Luego se crea un botón con `tk.Button()`. El texto que aparece es `Cambiar estado`. Su función se conecta con `self.cambiar_espacio(e)` mediante `command`.

En esta parte se utiliza `lambda e=espacio` para que cada botón quede relacionado con el espacio correspondiente. Así, al presionar un botón, se modifica el lugar correcto y no otro diferente.

Después se crea el contador, que inicialmente tiene un texto vacío porque sus valores se actualizan más adelante.

También se crea `self.mensaje`, que sirve para mostrar las alertas del parqueadero.

Para el historial se utiliza otra etiqueta con el texto `Historial de eventos` y una lista gráfica creada con `tk.Listbox()`. Esta lista permite mostrar los movimientos que se van registrando.

Finalmente se crea el botón `Limpiar historial`. Su acción está conectada con `self.limpiar_historial`, de manera que al presionarlo se borran los registros.

## Cambios de ocupación desde los botones

Cuando el usuario presiona el botón de un espacio, se ejecuta `cambiar_espacio(self, espacio)`.

Esta función recibe el espacio que se quiere modificar. Primero utiliza `espacio.cambiar_estado()` y guarda el resultado en la variable `estado`.

Después se utiliza una condición `if`. Si el resultado es verdadero, se prepara un mensaje indicando que el espacio quedó ocupado. En caso contrario, se prepara un mensaje indicando que quedó libre.

El mensaje se guarda en el historial utilizando `self.historial.agregar_evento(mensaje)`. El resultado se almacena en la variable `evento`.

Luego se utiliza `self.lista.insert(tk.END, evento)` para agregar el nuevo registro al final de la lista que aparece en la ventana.

Al terminar, se llama a `self.actualizar()` para que los colores, los contadores y las alertas muestren la información nueva.

## Actualización de la información

La función `actualizar(self)` se encarga de mantener la ventana al día.

Primero utiliza un ciclo `for` para recorrer los espacios del parqueadero. También utiliza `enumerate()` para obtener la posición de cada elemento dentro de la lista.

En cada recorrido se consulta el estado del espacio mediante `espacio.actualizar_estado()`.

Si está ocupado, se prepara el texto correspondiente y se utiliza el color rojo. Si está libre, se utiliza el color verde.

Después, mediante `self.etiquetas[i].config(text=texto, fg=color)`, se cambia lo que aparece en la etiqueta correspondiente. Esto permite que el usuario identifique fácilmente el estado de cada lugar.

A continuación se llaman las funciones `contar_libres()` y `contar_ocupados()` de la clase `Parqueadero`. Los resultados se guardan en las variables `libres` y `ocupados`.

Con estos valores se actualiza el contador de la ventana mediante `self.contador.config()`. De esta manera, cada vez que cambia un espacio, también cambia la cantidad de lugares disponibles y ocupados.

Después se consulta la clase `Alerta` mediante `self.alerta.verificar_parqueadero(self.parqueadero.espacios)`. El mensaje que devuelve se guarda en la variable `mensaje` y se muestra en pantalla utilizando `self.mensaje.config(text=mensaje)`.

Al final aparece:

`self.ventana.after(2000, self.actualizar)`

Esta instrucción hace que la función se vuelva a ejecutar después de 2000 milisegundos, es decir, cada dos segundos. Así se revisa periódicamente el estado del parqueadero sin tener que cerrar y abrir la ventana.

## Limpieza del historial desde la ventana

Cuando el usuario presiona el botón para limpiar el historial, se ejecuta `limpiar_historial(self)`.

Dentro de esta función se utiliza `self.historial.limpiar()` para borrar los eventos que están guardados en la clase Historial.

Después se utiliza `self.lista.delete(0, tk.END)`. Esta instrucción elimina los elementos que aparecen en la lista gráfica, desde el primero hasta el último.

Se necesitan las dos instrucciones porque una limpia los registros guardados y la otra limpia lo que se muestra en la ventana. Así, el historial queda vacío tanto en la parte interna del programa como en la pantalla.

# Inicio del programa – main.py

El archivo `main.py` es el encargado de poner en funcionamiento todo el proyecto. Desde aquí se importan las clases de los demás archivos y se crean los objetos necesarios.

Al comienzo se encuentra:

`import tkinter as tk`

Se importa Tkinter porque se necesita crear la ventana principal del programa.

Después aparecen las importaciones de las clases:

`from sensores import Sensor`

`from espacios import Espacio, Parqueadero`

`from historial import Historial`

`from alertas import Alerta`

`from interfaz import Interfaz`

Cada instrucción permite utilizar una clase que se encuentra guardada en otro archivo. Esto demuestra cómo se conectan los diferentes módulos del proyecto.

Luego se crea la función:

`def iniciar_programa():`

Esta función reúne las instrucciones necesarias para iniciar el sistema.

Primero se utiliza `ventana = tk.Tk()` para crear la ventana principal. Esta es la ventana que después recibe todos los elementos gráficos.

A continuación se crean los tres sensores:

`sensor1 = Sensor(1)`

`sensor2 = Sensor(2)`

`sensor3 = Sensor(3)`

Cada uno recibe un número para poder identificarlo.

Después se crean los tres espacios y se relaciona cada uno con su sensor:

`espacio1 = Espacio(1, sensor1)`

`espacio2 = Espacio(2, sensor2)`

`espacio3 = Espacio(3, sensor3)`

De esta manera, cada espacio tiene su propio sensor y puede consultar su distancia para determinar si está libre u ocupado.

Luego se crea el objeto del parqueadero:

`parqueadero = Parqueadero([espacio1, espacio2, espacio3])`

Aquí se envía una lista con los tres espacios. Así la clase Parqueadero puede administrarlos y realizar los conteos.

También se crean los objetos que manejan los registros y las alertas:

`historial = Historial()`

`alerta = Alerta()`

Finalmente se conectan todos los elementos con la interfaz:

`Interfaz(ventana, parqueadero, historial, alerta)`

Con esta instrucción se crea la ventana y se envían los objetos que necesita para funcionar.

Para mantener la ventana abierta se utiliza:

`ventana.mainloop()`

Esta instrucción inicia el ciclo principal de Tkinter. Permite que la ventana permanezca abierta y responda a las acciones del usuario, como presionar los botones.

Al final del archivo aparece:

`if __name__ == "__main__":`

`iniciar_programa()`

Esta condición permite ejecutar la función de inicio cuando el archivo `main.py` se ejecuta directamente. De esta manera, el programa comienza desde un solo punto y se evita iniciar automáticamente cuando el archivo se importa desde otro módulo.

# Relación entre los archivos

Aunque el proyecto está dividido en varios archivos, todos trabajan juntos.

Primero, `main.py` crea los sensores, los espacios y los objetos necesarios para iniciar el sistema. Después, la clase `Interfaz` utiliza esos objetos para construir la ventana.

Cuando el usuario presiona el botón de un espacio, la interfaz llama a la clase `Espacio`. Esta se comunica con `Sensor` para cambiar la distancia y comprobar el estado.

Después, el cambio se registra en `Historial` y se actualizan los contadores y los mensajes mediante las clases `Parqueadero` y `Alerta`.

Finalmente, la información aparece en la ventana creada con Tkinter.

Esta organización permite que cada clase tenga una tarea definida y que el programa pueda mantenerse y modificarse con mayor facilidad.

# Pruebas realizadas

Durante el desarrollo se puede comprobar el funcionamiento del sistema mediante las siguientes pruebas:

- Al iniciar el programa, los tres espacios deben aparecer como libres.
- Al presionar el botón de un espacio, debe cambiar a ocupado.
- Al presionar nuevamente el mismo botón, debe volver a aparecer como libre.
- El contador debe cambiar según la cantidad de espacios libres y ocupados.
- Cuando todos los espacios están ocupados, debe aparecer el mensaje de parqueadero lleno.
- Cuando todos están libres, debe aparecer el mensaje correspondiente.
- Cada cambio debe quedar registrado en el historial con su hora.
- Al presionar el botón para limpiar el historial, los registros deben desaparecer de la lista.

# Conclusión

Con el desarrollo de este proyecto se logró construir una simulación de un parqueadero inteligente utilizando Python y Tkinter. Se trabajó con clases y archivos independientes para organizar mejor el código y facilitar su comprensión.

Durante el desarrollo se utilizaron variables, condiciones, ciclos, listas, funciones y objetos. También se aprendió a conectar diferentes clases para que trabajaran juntas dentro de un mismo programa.

Una parte importante fue conseguir que el estado de los espacios se actualizara automáticamente y que la ventana mostrara los cambios realizados. Además, se agregó el historial para guardar los movimientos y las alertas para informar sobre la disponibilidad del parqueadero.

El resultado es un programa que permite simular la entrada y salida de vehículos, controlar tres espacios y visualizar la información de una manera sencilla.