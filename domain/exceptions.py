class BusinessException(Exception):
    """Excepción base del dominio de tienda"""
    pass

class ProductoNoEncontradoException(BusinessException):
    def __init__(self, id_producto: str):
        super().__init__(f"ERROR: El producto {id_producto} no existe.")

class StockInsuficienteException(BusinessException):
    def __init__(self, nombre: str, disponible: int):
        super().__init__(f"ERROR: Stock insuficiente para {nombre}. Solo quedan {disponible} unidades.")