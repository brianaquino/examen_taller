import aio_pika
import json
from app.ports.message_broker import MessageBroker


class RabbitMQProducer(MessageBroker):    

    def __init__(self, host: str = "localhost", queue_name: str = "tareas_cola"):
        self.host = host
        self.queue_name = queue_name

    async def enviar(self, mensaje: dict):
        
        try:
            connection = await aio_pika.connect_robust(f"amqp://guest:guest@{self.host}/")
            
            async with connection:
                channel = await connection.channel()
                
                # Declarar la cola si no existe
                queue = await channel.declare_queue(self.queue_name, durable=True)
                
                # Enviar el mensaje
                message = aio_pika.Message(
                    body=json.dumps(mensaje).encode(),
                    delivery_mode=aio_pika.DeliveryMode.PERSISTENT
                )
                
                await channel.default_exchange.publish(message, routing_key=self.queue_name)
                
                print(f"✓ Mensaje enviado a RabbitMQ: {mensaje}")
                return True
                
        except Exception as e:
            print(f"✗ Error al enviar mensaje a RabbitMQ: {e}")
            return False
