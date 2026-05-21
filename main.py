from infrastructure.persistence import JsonTiendaRepository
from infrastructure.notifications import TwilioSMSService, EnvioFactory
from application.services import ProcesarPedidoUseCase
from application.dtos import PedidoDTO

if __name__ == "__main__":
    print("--- INICIALIZANDO TIENDA CON CAPAS LIMPIAS ---")
    
    # 1. Inicializar Infraestructura externa
    repo_datos = JsonTiendaRepository()
    repo_datos.cargar_datos_demo()
    servicio_sms = TwilioSMSService()
    
    # 2. Inyección de dependencias al Caso de Uso
    caso_uso = ProcesarPedidoUseCase(inv_repo=repo_datos, fin_repo=repo_datos, notificador=servicio_sms)
    
    # --- PRUEBA 1: Compra exitosa (Laptop en Pichincha por cliente VIP) ---
    try:
        pedido_juan = PedidoDTO(id_producto="PROD01", cantidad=1, provincia="Pichincha", es_vip=True)
        estrategia = EnvioFactory.obtener_estrategia_por_provincia(pedido_juan.provincia)
        
        caso_uso.ejecutar(pedido_juan, estrategia)
    except Exception as e:
        print(f"Error inesperado en Pedido 1: {e}")

    # --- PRUEBA 2: Compra fallida (Celular sin stock en Guayas) ---
    try:
        pedido_maria = PedidoDTO(id_producto="PROD02", cantidad=1, provincia="Guayas", es_vip=False)
        estrategia = EnvioFactory.obtener_estrategia_por_provincia(pedido_maria.provincia)
        
        caso_uso.ejecutar(pedido_maria, estrategia)
    except Exception as e:
        print(f"\n[SISTEMA PROTEGIDO] Capturado correctamente: {e}")

    print(f"\nCaja Final acumulada en la Tienda: ${repo_datos.obtener_caja_total():.2f}")