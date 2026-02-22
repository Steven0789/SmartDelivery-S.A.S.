from pedido import Pedido
from ruta import MotorRutas
from repartidor import Repartidor, AsignadorRepartidores
from tarifas import CalculadoraTarifas

pedido1 = Pedido(1, "Laura Gómez", "Santa rita mz5 lote 12", 3)

motor = MotorRutas()
distancia, tiempo = motor.calcular_ruta("Bodega Central", pedido1.direccion)

print("Distancia:", distancia)
print("Tiempo estimado:", tiempo, "min")

rep1 = Repartidor("Keider")
rep2 = Repartidor("Melvis")
rep3 = Repartidor("Neil")

lista_repartidores = [rep1, rep2, rep3]

asignador = AsignadorRepartidores()
repartidor_asignado = asignador.asignar(lista_repartidores)

if repartidor_asignado:
    print("Repartidor asignado:", repartidor_asignado.nombre)
else:
    print("No hay repartidores disponibles")

calculadora = CalculadoraTarifas()
tarifa = calculadora.calcular_tarifa(distancia, pedido1.peso, clima="lluvia")

print("Tarifa final:", tarifa)

pedido1.actualizar_estado("En camino")
print(pedido1.mostrar_info())