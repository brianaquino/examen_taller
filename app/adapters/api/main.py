from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

from app.domain.usuario import Usuario, Paquete
from app.application.usuario_service import UsuarioService
from app.application.paquete_service import PaqueteService
from app.adapters.database.mysql_repository import MySQLUsuarioRepository, MySQLPaqueteRepository, MySQLTicketDespachoRepository
from app.adapters.messaging.rabbitmq_producer import RabbitMQProducer

app = FastAPI(title="API de Envíos")


repo_usuario = MySQLUsuarioRepository()
repo_paquete = MySQLPaqueteRepository()
repo_ticket = MySQLTicketDespachoRepository()
broker = RabbitMQProducer()

usuario_service = UsuarioService(repo_usuario, broker)
paquete_service = PaqueteService(repo_paquete, repo_ticket, broker)


class UsuarioRequest(BaseModel):
    usuario: str
    contraseña: str

class PaqueteRequest(BaseModel):
    guia: str
    destino: str
    peso: float



@app.post("/usuarios", tags=["Usuarios"])
async def crear_usuario(datos: UsuarioRequest):
    """Crea un nuevo usuario"""
    user = Usuario(None, datos.usuario, datos.contraseña)
    await usuario_service.crear_usuario(user)
    return {"status": "Usuario creado", "usuario": datos.usuario}

@app.get("/usuarios", tags=["Usuarios"])
def listar_usuarios():
    """Lista todos los usuarios"""
    return usuario_service.listar_usuarios()

@app.put("/usuarios/{id}", tags=["Usuarios"])
async def actualizar_usuario(id: int, datos: UsuarioRequest):
    """Actualiza un usuario existente"""
    user = Usuario(id, datos.usuario, datos.contraseña)
    await usuario_service.actualizar_usuario(id, user)
    return {"status": "Usuario actualizado", "id": id}

@app.delete("/usuarios/{id}", tags=["Usuarios"])
async def eliminar_usuario(id: int):
    """Elimina un usuario"""
    await usuario_service.eliminar_usuario(id)
    return {"status": "Usuario eliminado", "id": id}


@app.post("/paquetes", tags=["Paquetes"])
async def registrar_paquete(datos: PaqueteRequest):

    resultado = await paquete_service.registrar_paquete(
        guia=datos.guia,
        destino=datos.destino,
        peso=datos.peso
    )
    return resultado

@app.get("/paquetes", tags=["Paquetes"])
def listar_paquetes():
    """Lista todos los paquetes registrados"""
    paquetes = paquete_service.listar_paquetes()
    return paquetes

@app.get("/paquetes/{id}", tags=["Paquetes"])
def obtener_paquete(id: str):
    """Obtiene los detalles de un paquete específico"""
    paquete = paquete_service.obtener_paquete(id)
    if not paquete:
        raise HTTPException(status_code=404, detail="Paquete no encontrado")
    return paquete

@app.put("/paquetes/{id}", tags=["Paquetes"])
async def actualizar_paquete(
    id: str,
    guia: Optional[str] = None,
    destino: Optional[str] = None,
    peso: Optional[float] = None
):
    """Actualiza un paquete existente"""
    paquete = await paquete_service.actualizar_paquete(id, guia, destino, peso)
    if not paquete:
        raise HTTPException(status_code=404, detail="Paquete no encontrado")
    return {"status": "Paquete actualizado", "paquete": paquete}

@app.delete("/paquetes/{id}", tags=["Paquetes"])
async def eliminar_paquete(id: str):
    """Elimina un paquete"""
    resultado = await paquete_service.eliminar_paquete(id)
    return resultado


@app.get("/tickets", tags=["Tickets"])
def listar_tickets():
    """Lista todos los tickets de despacho"""
    tickets = paquete_service.listar_tickets()
    return tickets

@app.get("/tickets/paquete/{paquete_id}", tags=["Tickets"])
def obtener_ticket_por_paquete(paquete_id: str):
    """Obtiene el ticket de despacho de un paquete específico"""
    ticket = paquete_service.obtener_ticket_por_paquete(paquete_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket no encontrado")
    return ticket


@app.get("/health", tags=["Health"])
def health_check():
    """Verifica el estado de la API"""
    return {"status": "OK", "mensaje": "API funcionando correctamente"}

