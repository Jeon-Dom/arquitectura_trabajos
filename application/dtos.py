from dataclasses import dataclass

@dataclass(frozen=True)
class PedidoDTO:
    id_producto: str
    cantidad: int
    provincia: str
    es_vip: bool