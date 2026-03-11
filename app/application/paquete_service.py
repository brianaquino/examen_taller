from app.domain.usuario import Paquete, TicketDespacho
from uuid import uuid4

class PaqueteService:
    """Servicio de aplicación para gestionar paquetes"""

    def __init__(self, paquete_repository, ticket_repository, broker):
        self.paquete_repository = paquete_repository
        self.ticket_repository = ticket_repository
        self.broker = broker

    async def registrar_paquete(self, guia: str, destino: str, peso: float):
        """
        Registra un nuevo paquete y envía un mensaje a RabbitMQ
        para que se cree el ticket de despacho
        """
        # Crear paquete en el dominio
        paquete = Paquete(
            id=str(uuid4()),
            guia=guia,
            destino=destino,
            peso=peso,
            estado="registrado"
        )

        # Guardar paquete en la base de datos
        self.paquete_repository.crear(paquete)

        # Enviar mensaje a RabbitMQ para procesar el ticket
        await self.broker.enviar({
            "accion": "crear_ticket",
            "paquete_id": paquete.id,
            "guia": guia,
            "destino": destino,
            "peso": peso
        })

        return {
            "id": paquete.id,
            "guia": guia,
            "destino": destino,
            "peso": peso,
            "estado": "registrado",
            "mensaje": "Paquete registrado. Ticket en procesamiento..."
        }

    def listar_paquetes(self):
        """Lista todos los paquetes"""
        return self.paquete_repository.listar()

    def obtener_paquete(self, id: str):
        """Obtiene un paquete por ID"""
        return self.paquete_repository.obtener_por_id(id)

    async def actualizar_paquete(self, id: str, guia: str = None, destino: str = None, peso: float = None):
        """Actualiza un paquete"""
        paquete = self.paquete_repository.obtener_por_id(id)
        if not paquete:
            return None

        if guia:
            paquete.guia = guia
        if destino:
            paquete.destino = destino
        if peso:
            paquete.peso = peso

        self.paquete_repository.actualizar(id, paquete)
        return paquete

    async def eliminar_paquete(self, id: str):
        """Elimina un paquete"""
        self.paquete_repository.eliminar(id)
        return {"mensaje": f"Paquete {id} eliminado"}

    def listar_tickets(self):
        """Lista todos los tickets de despacho"""
        return self.ticket_repository.listar()

    def obtener_ticket_por_paquete(self, paquete_id: str):
        """Obtiene el ticket de despacho de un paquete"""
        return self.ticket_repository.obtener_por_paquete_id(paquete_id)
