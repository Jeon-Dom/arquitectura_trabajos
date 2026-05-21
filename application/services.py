from domain.interfaces import InventarioRepository, FinanzasTiendaRepository, NotificationService, CalculadoraEnvioStrategy
from domain.exceptions import ProductoNoEncontradoException
from application.dtos import PedidoDTO

class ProcesarPedidoUseCase:
    def __init__(self, inv_repo: InventarioRepository, fin_repo: FinanzasTiendaRepository, notificador: NotificationService):
        self.inv_repo = inv_repo
        self.fin_repo = fin_repo
        self.notificador = notificador

    def ejecutar(self, dto: PedidoDTO, estrategia_envio: CalculadoraEnvioStrategy):
        print(f"\n[CASO DE USO] Iniciando procesamiento de pedido para: {dto.id_producto}")
        
        # 1. Buscar producto mediante abstracción
        producto = self.inv_repo.obtener_por_id(dto.id_producto)
        if not producto:
            raise ProductoNoEncontradoException(dto.id_producto)

        # 2. Operar el dominio
        producto.verificar_y_restar_stock(dto.cantidad)
        total_con_iva = producto.calcular_total_con_iva(dto.cantidad)

        # 3. Calcular envío con patrón estrategia
        costo_envio = estrategia_envio.calcular_envio(total_con_iva, dto.es_vip)
        monto_final_cobrado = total_con_iva + costo_envio

        # 4. Guardar datos
        self.inv_repo.guardar(producto)
        self.fin_repo.registrar_venta_total(monto_final_cobrado)

        # 5. Enviar mensaje de alerta
        msg = f"SMS: Despachado {dto.cantidad}x {producto.nombre} hacia {dto.provincia}. Total: ${monto_final_cobrado:.2f}"
        self.notificador.enviar_notificacion_despacho(msg)