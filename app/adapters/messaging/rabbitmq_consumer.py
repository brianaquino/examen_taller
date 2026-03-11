import pika
import json
import asyncio
from datetime import datetime
from uuid import uuid4

from app.adapters.database.mysql_repository import (
    MySQLUsuarioRepository, 
    MySQLPaqueteRepository,
    MySQLTicketDespachoRepository
)
from app.domain.usuario import Usuario, Paquete, TicketDespacho


class RabbitMQConsumer:
    """Consumidor de RabbitMQ que procesa mensajes de forma asíncrona"""
    
    def __init__(self, host: str = "localhost", queue_name: str = "tareas_cola"):
        self.host = host
        self.queue_name = queue_name
        self.repo_usuario = MySQLUsuarioRepository()
        self.repo_paquete = MySQLPaqueteRepository()
        self.repo_ticket = MySQLTicketDespachoRepository()

    def procesar_mensaje(self, ch, method, properties, body):
        """Callback para procesar mensajes recibidos"""
        try:
            data = json.loads(body.decode())
            accion = data.get("accion")

            print(f"\n{'='*60}")
            print(f"📨 Mensaje recibido en RabbitMQ")
            print(f"{'='*60}")
            print(f"Acción: {accion}")
            print(f"Datos: {json.dumps(data, indent=2, ensure_ascii=False)}")
            
            # ==================== OPERACIONES DE USUARIOS ====================
            
            if accion == "crear":
                usuario = Usuario(None, data["usuario"], data["contraseña"])
                self.repo_usuario.crear(usuario)
                print(f"✓ Usuario '{data['usuario']}' creado en MySQL")

            elif accion == "actualizar":
                usuario = Usuario(data["id"], data["usuario"], data["contraseña"])
                self.repo_usuario.actualizar(data["id"], usuario)
                print(f"✓ Usuario ID {data['id']} actualizado en MySQL")

            elif accion == "eliminar":
                self.repo_usuario.eliminar(data["id"])
                print(f"✓ Usuario ID {data['id']} eliminado de MySQL")

            # ==================== OPERACIONES DE PAQUETES ====================
            
            elif accion == "crear_ticket":
                # Crear ticket de despacho cuando se registra un paquete
                numero_ticket = f"TICKET-{str(uuid4())[:8].upper()}"
                
                ticket = TicketDespacho(
                    id=str(uuid4()),
                    paquete_id=data["paquete_id"],
                    numero_ticket=numero_ticket,
                    estado="pendiente",
                    fecha_creacion=datetime.now().isoformat()
                )
                
                self.repo_ticket.crear(ticket)
                
                # Guardar en archivo de log TXT
                self.guardar_log_despacho(data, numero_ticket)
                
                print(f"✓ Ticket '{numero_ticket}' creado para paquete {data['paquete_id']}")
                print(f"✓ Log guardado en archivo de despacho")

            else:
                print(f"⚠ Acción desconocida: {accion}")

            # Confirmar que el mensaje fue procesado
            ch.basic_ack(delivery_tag=method.delivery_tag)
            print(f"{'='*60}\n")
            
        except Exception as e:
            print(f"✗ Error procesando mensaje: {e}")
            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)

    def guardar_log_despacho(self, data: dict, numero_ticket: str):
        """Guarda información del despacho en un archivo TXT"""
        try:
            with open("despachos.txt", "a", encoding="utf-8") as archivo:
                archivo.write(f"\n{'='*70}\n")
                archivo.write(f"TICKET DE DESPACHO\n")
                archivo.write(f"{'='*70}\n")
                archivo.write(f"Número de Ticket: {numero_ticket}\n")
                archivo.write(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                archivo.write(f"Guía: {data.get('guia', 'N/A')}\n")
                archivo.write(f"Destino: {data.get('destino', 'N/A')}\n")
                archivo.write(f"Peso: {data.get('peso', 'N/A')} kg\n")
                archivo.write(f"Estado: Pendiente de despacho\n")
                archivo.write(f"ID Paquete: {data.get('paquete_id', 'N/A')}\n")
                archivo.write(f"{'='*70}\n")
        except Exception as e:
            print(f"Error guardando log: {e}")

    def iniciar(self):
        """Inicia el consumidor de RabbitMQ"""
        try:
            print("🚀 Iniciando consumidor RabbitMQ...")
            print(f"📍 Host: {self.host}")
            print(f"📍 Cola: {self.queue_name}\n")
            
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host=self.host,
                    heartbeat=600,
                    blocked_connection_timeout=300
                )
            )
            
            channel = connection.channel()
            
            # Declarar la cola
            channel.queue_declare(queue=self.queue_name, durable=True)
            
            # Configurar la calidad de servicio
            channel.basic_qos(prefetch_count=1)
            
            # Configurar el callback
            channel.basic_consume(
                queue=self.queue_name,
                on_message_callback=self.procesar_mensaje
            )
            
            print(f"✓ Consumidor conectado. Esperando mensajes en '{self.queue_name}'...")
            print("Presione CTRL+C para detener\n")
            
            channel.start_consuming()
            
        except Exception as e:
            print(f"✗ Error iniciando consumidor: {e}")
        finally:
            if 'connection' in locals():
                connection.close()
                print("Conexión cerrada")


def main():
    """Función principal para ejecutar el consumidor"""
    consumer = RabbitMQConsumer(host="localhost", queue_name="tareas_cola")
    consumer.iniciar()


if __name__ == "__main__":
    main()


    channel.queue_declare(queue="usuarios_queue")

    channel.basic_consume(
        queue="usuarios_queue",
        on_message_callback=callback,
        auto_ack=True
    )

    print("Esperando mensajes...")

    channel.start_consuming()


if __name__ == "__main__":
    main()