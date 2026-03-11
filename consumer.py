
from app.adapters.messaging.rabbitmq_consumer import RabbitMQConsumer

if __name__ == "__main__":
    consumer = RabbitMQConsumer(host="localhost", queue_name="tareas_cola")
    consumer.iniciar()
