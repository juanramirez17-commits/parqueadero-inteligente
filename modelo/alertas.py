
class Alerta:

    def verificar_parqueadero(self, espacios):

        ocupados = 0
        libres = 0
        sin_lectura = 0

        for espacio in espacios:

            estado = espacio.actualizar_estado()

            if estado is True:
                ocupados += 1

            elif estado is False:
                libres += 1

            else:
                sin_lectura += 1

        if sin_lectura > 0:
            return "Esperando informacion de los sensores"

        if ocupados == len(espacios):
            return "ALERTA: Parqueadero lleno"

        if libres == len(espacios):
            return "Todos los espacios estan libres"

        return "Hay espacios disponibles"
