
class Alerta:

    def verificar_parqueadero(self, espacios):

        ocupados = 0
        libres = 0
        sin_lectura = 0

        # Revisar el estado de cada espacio
        for espacio in espacios:

            estado = espacio.actualizar_estado()

            if estado is True:

                ocupados += 1

            elif estado is False:

                libres += 1

            else:

                sin_lectura += 1

        # Verificar si hay sensores sin información
        if sin_lectura > 0:

            return "Esperando informacion de los sensores"

        # Verificar si todos los espacios están ocupados
        if ocupados == len(espacios):

            return "ALERTA: Parqueadero lleno"

        # Verificar si todos los espacios están libres
        if libres == len(espacios):

            return "Todos los espacios estan libres"

        # Mensaje cuando todavía hay espacios disponibles
        return "Hay espacios disponibles"
