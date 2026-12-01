
class Alerta:
    def verificar_parqueadero(self, espacios):
        ocupados = sum(
            1 for espacio in espacios
            if espacio.actualizar_estado()
        )

        if ocupados == len(espacios):
            return "ALERTA: Parqueadero lleno"

        if ocupados == 0:
            return "Todos los espacios estan libres"

        return "Hay espacios disponibles"
 