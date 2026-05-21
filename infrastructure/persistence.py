import json
from typing import Dict, Optional
from domain.interfaces import InventarioRepository, FinanzasTiendaRepository
from domain.entities import Producto

class JsonTiendaRepository(InventarioRepository, FinanzasTiendaRepository):
    def __init__(self, path: str = "tienda_dump.json"):
        self.path = path
        self._productos: Dict[str, Producto] = {}
        self._caja_total: float = 0.0

    def cargar_datos_demo(self):
        # Semilla inicial de productos
        self._productos["PROD01"] = Producto("PROD01", "Laptop", 800.0, 5)
        self._productos["PROD02"] = Producto("PROD02", "Celular", 300.0, 0)
        self._confirmar_cambios()

    def obtener_por_id(self, id_producto: str) -> Optional[Producto]:
        return self._productos.get(id_producto)

    def guardar(self, producto: Producto):
        self._productos[producto.id_producto] = producto
        self._confirmar_cambios()

    def registrar_venta_total(self, monto: float):
        self._caja_total += monto
        self._confirmar_cambios()

    def obtener_caja_total(self) -> float:
        return self._caja_total

    def _confirmar_cambios(self):
        data = {
            "productos": {k: v.__dict__ for k, v in self._productos.items()},
            "caja_total": self._caja_total
        }
        with open(self.path, "w") as f:
            json.dump(data, f, indent=4)
        print("[INFRAESTRUCTURA] Base de datos JSON actualizada con éxito.")