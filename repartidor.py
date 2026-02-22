import random

class Repartidor:
    def __init__(self, nombre, disponible=True):
        self.nombre = nombre
        self.disponible = disponible

class AsignadorRepartidores:
    def asignar(self, lista_repartidores):
        disponibles = [r for r in lista_repartidores if r.disponible]

        if not disponibles:
            return None

        repartidor = random.choice(disponibles)
        repartidor.disponible = False
        return repartidor