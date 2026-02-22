class Pedido:
    def __init__(self, id_pedido, cliente, direccion, peso):
        self.id_pedido = id_pedido
        self.cliente = cliente
        self.direccion = direccion
        self.peso = peso
        self.estado = "Pendiente"

    def actualizar_estado(self, nuevo_estado):
        self.estado = nuevo_estado

    def mostrar_info(self):
        return f"Pedido {self.id_pedido} - Cliente: {self.cliente} - Estado: {self.estado}"