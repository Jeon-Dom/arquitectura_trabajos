from abc import ABC, abstractmethod
from typing import List, Optional
from domain.entities import Producto

class InventarioRepository(ABC):
    @abstractmethod
    def obtener_por_id(self, id_producto: str) -> Optional[Producto]:
        pass
    
    @abstractmethod
    def guardar(self, producto: Producto):
        pass

class FinanzasTiendaRepository(ABC):
    @abstractmethod
    def registrar_venta_total(self, monto: float):
        pass
    @abstractmethod
    def obtener_caja_total(self) -> float:
        pass

class CalculadoraEnvioStrategy(ABC):
    @abstractmethod
    def calcular_envio(self, total_compra: float, es_vip: bool) -> float:
        pass

class NotificationService(ABC):
    @abstractmethod
    def enviar_notificacion_despacho(self, mensaje: str):
        pass