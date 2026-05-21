from dataclasses import dataclass
from domain.exceptions import StockInsuficienteException

@dataclass
class Producto:
    id_producto: str
    nombre: str
    precio: float
    cantidad_stock: int

    def verificar_y_restar_stock(self, cantidad: int):
        if self.cantidad_stock < cantidad:
            raise StockInsuficienteException(self.nombre, self.cantidad_stock)
        self.cantidad_stock -= cantidad

    def calcular_total_con_iva(self, cantidad: int, tasa_iva: float = 0.15) -> float:
        subtotal = self.precio * cantidad
        return subtotal + (subtotal * tasa_iva)