class MotorRutas:
    def calcular_ruta(self, origen, destino):
        # Simulación simple
        distancia = len(origen) + len(destino)
        tiempo_estimado = distancia * 2  # minutos simulados
        return distancia, tiempo_estimado