from domain.interfaces import NotificationService
from domain.interfaces import CalculadoraEnvioStrategy

class TwilioSMSService(NotificationService):
    def enviar_notificacion_despacho(self, mensaje: str):
        print(f"[INFRAESTRUCTURA SMS] -> {mensaje}")

# --- ESTRATEGIAS INDEPENDIENTES DE ENVÍO ---
class EnvioPichinchaStrategy(CalculadoraEnvioStrategy):
    def calcular_envio(self, total_compra: float, es_vip: bool) -> float:
        if es_vip and total_compra > 500:
            return 0.0
        return 3.50

class EnvioProvinciasPrincipalesStrategy(CalculadoraEnvioStrategy):
    def calcular_envio(self, total_compra: float, es_vip: bool) -> float:
        if es_vip and total_compra > 500:
            return 0.0
        return 5.50

class EnvioRestoPaisStrategy(CalculadoraEnvioStrategy):
    def calcular_envio(self, total_compra: float, es_vip: bool) -> float:
        return 7.00

class EnvioFactory:
    """Fábrica estática para decidir qué estrategia usar según la provincia de Ecuador"""
    @staticmethod
    def obtener_estrategia_por_provincia(provincia: str) -> CalculadoraEnvioStrategy:
        if provincia == "Pichincha":
            return EnvioPichinchaStrategy()
        elif provincia in ["Guayas", "Azuay", "Manabí"]:
            return EnvioProvinciasPrincipalesStrategy()
        return EnvioRestoPaisStrategy()