class MotorLogistico:

    def procesar_envio(self, origen, destino, peso=1, *servicios_extra, **configuracion):
        """
        origen: punto de salida
        destino: punto de entrega
        peso: peso del paquete (por defecto 1kg)
        *servicios_extra: servicios adicionales (seguro, express, etc.)
        **configuracion: parámetros dinámicos (clima, prioridad, etc.)
        """
        print("=== PROCESAMIENTO LOGÍSTICO ===")

        print(f"Peso del paquete: {peso} kg")
        
        distancia = len(origen) + len(destino)
        tarifa = 5000 + (distancia * 100) + (peso * 200)

        if servicios_extra:
            print("Servicios adicionales:")
            for servicio in servicios_extra:
                print("-", servicio)
                tarifa += 1000

        if configuracion.get("clima") == "lluvia":
            print("Recargo por lluvia aplicado")
            tarifa *= 1.20

        if configuracion.get("prioridad") == "alta":
            print("Recargo por prioridad alta")
            tarifa *= 1.15

        print(f"Tarifa final: {tarifa}")
        print("===============================")

        return tarifa