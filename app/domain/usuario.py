from datetime import datetime
from uuid import uuid4

class Usuario:

    def __init__(self, id, usuario, contraseña):
        self.id = id
        self.usuario = usuario
        self.contraseña = contraseña


class Paquete:
    
    
    def __init__(self, id=None, guia=None, destino=None, peso=None, estado="registrado"):
        self.id = id or str(uuid4())
        self.guia = guia
        self.destino = destino
        self.peso = peso
        self.estado = estado
        self.fecha_creacion = datetime.now().isoformat()

class TicketDespacho:
    def __init__(self, id=None, paquete_id=None, numero_ticket=None, estado="pendiente", fecha_creacion=None):
        self.id = id or str(uuid4())
        self.paquete_id = paquete_id
        self.numero_ticket = numero_ticket
        self.estado = estado
        self.fecha_creacion = fecha_creacion or datetime.now().isoformat()