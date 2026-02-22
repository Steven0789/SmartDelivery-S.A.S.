class CalculadoraTarifas:
    def calcular_tarifa(self, distancia, peso, clima="normal"):
        tarifa_base = 5000
        tarifa = tarifa_base + (distancia * 100) + (peso * 200)

        if clima == "lluvia":
            tarifa *= 1.20  # 20% adicional

        return tarifa