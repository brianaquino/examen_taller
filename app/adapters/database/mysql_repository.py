import mysql.connector
from mysql.connector import Error
from datetime import datetime

from app.ports.usuario_repository import UsuarioRepository
from app.ports.paquete_repository import PaqueteRepository
from app.ports.ticket_despacho_repository import TicketDespachoRepository
from app.domain.usuario import Usuario, Paquete, TicketDespacho


class MySQLConnection:
    """Clase para gestionar la conexión a MySQL"""
    
    @staticmethod
    def conectar():
        try:
            return mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="envios_db"
            )
        except Error as e:
            print(f"Error al conectar a MySQL: {e}")
            return None


class MySQLUsuarioRepository(UsuarioRepository):
    """Adaptador MySQL para Usuario"""

    def __init__(self):
        self.db = MySQLConnection.conectar()

    def crear(self, usuario: Usuario):
        cursor = self.db.cursor()
        try:
            cursor.execute(
                "INSERT INTO usuarios (usuario, contraseña) VALUES (%s, %s)",
                (usuario.usuario, usuario.contraseña)
            )
            self.db.commit()
            print(f"Usuario {usuario.usuario} creado exitosamente")
        except Error as e:
            self.db.rollback()
            print(f"Error al crear usuario: {e}")
        finally:
            cursor.close()

    def listar(self):
        cursor = self.db.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM usuarios")
            return cursor.fetchall()
        except Error as e:
            print(f"Error al listar usuarios: {e}")
            return []
        finally:
            cursor.close()

    def obtener_por_id(self, id):
        cursor = self.db.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM usuarios WHERE id = %s", (id,))
            return cursor.fetchone()
        except Error as e:
            print(f"Error al obtener usuario: {e}")
            return None
        finally:
            cursor.close()

    def actualizar(self, id, usuario: Usuario):
        cursor = self.db.cursor()
        try:
            cursor.execute(
                "UPDATE usuarios SET usuario = %s, contraseña = %s WHERE id = %s",
                (usuario.usuario, usuario.contraseña, id)
            )
            self.db.commit()
            print(f"Usuario {id} actualizado exitosamente")
        except Error as e:
            self.db.rollback()
            print(f"Error al actualizar usuario: {e}")
        finally:
            cursor.close()

    def eliminar(self, id):
        cursor = self.db.cursor()
        try:
            cursor.execute("DELETE FROM usuarios WHERE id = %s", (id,))
            self.db.commit()
            print(f"Usuario {id} eliminado exitosamente")
        except Error as e:
            self.db.rollback()
            print(f"Error al eliminar usuario: {e}")
        finally:
            cursor.close()


class MySQLPaqueteRepository(PaqueteRepository):
    """Adaptador MySQL para Paquete"""

    def __init__(self):
        self.db = MySQLConnection.conectar()

    def crear(self, paquete: Paquete):
        cursor = self.db.cursor()
        try:
            cursor.execute(
                """INSERT INTO paquetes (id, guia, destino, peso, estado, fecha_creacion) 
                   VALUES (%s, %s, %s, %s, %s, %s)""",
                (paquete.id, paquete.guia, paquete.destino, paquete.peso, 
                 paquete.estado, paquete.fecha_creacion)
            )
            self.db.commit()
            print(f"Paquete {paquete.guia} creado exitosamente")
        except Error as e:
            self.db.rollback()
            print(f"Error al crear paquete: {e}")
        finally:
            cursor.close()

    def listar(self):
        cursor = self.db.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM paquetes")
            return cursor.fetchall()
        except Error as e:
            print(f"Error al listar paquetes: {e}")
            return []
        finally:
            cursor.close()

    def obtener_por_id(self, id):
        cursor = self.db.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM paquetes WHERE id = %s", (id,))
            return cursor.fetchone()
        except Error as e:
            print(f"Error al obtener paquete: {e}")
            return None
        finally:
            cursor.close()

    def actualizar(self, id, paquete: Paquete):
        cursor = self.db.cursor()
        try:
            cursor.execute(
                """UPDATE paquetes SET guia = %s, destino = %s, peso = %s, 
                   estado = %s WHERE id = %s""",
                (paquete.guia, paquete.destino, paquete.peso, paquete.estado, id)
            )
            self.db.commit()
            print(f"Paquete {id} actualizado exitosamente")
        except Error as e:
            self.db.rollback()
            print(f"Error al actualizar paquete: {e}")
        finally:
            cursor.close()

    def eliminar(self, id):
        cursor = self.db.cursor()
        try:
            cursor.execute("DELETE FROM paquetes WHERE id = %s", (id,))
            self.db.commit()
            print(f"Paquete {id} eliminado exitosamente")
        except Error as e:
            self.db.rollback()
            print(f"Error al eliminar paquete: {e}")
        finally:
            cursor.close()


class MySQLTicketDespachoRepository(TicketDespachoRepository):
    """Adaptador MySQL para TicketDespacho"""

    def __init__(self):
        self.db = MySQLConnection.conectar()

    def crear(self, ticket: TicketDespacho):
        cursor = self.db.cursor()
        try:
            cursor.execute(
                """INSERT INTO tickets_despacho (id, paquete_id, numero_ticket, estado, fecha_creacion) 
                   VALUES (%s, %s, %s, %s, %s)""",
                (ticket.id, ticket.paquete_id, ticket.numero_ticket, 
                 ticket.estado, ticket.fecha_creacion)
            )
            self.db.commit()
            print(f"Ticket {ticket.numero_ticket} creado exitosamente")
        except Error as e:
            self.db.rollback()
            print(f"Error al crear ticket: {e}")
        finally:
            cursor.close()

    def listar(self):
        cursor = self.db.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM tickets_despacho")
            return cursor.fetchall()
        except Error as e:
            print(f"Error al listar tickets: {e}")
            return []
        finally:
            cursor.close()

    def obtener_por_id(self, id):
        cursor = self.db.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM tickets_despacho WHERE id = %s", (id,))
            return cursor.fetchone()
        except Error as e:
            print(f"Error al obtener ticket: {e}")
            return None
        finally:
            cursor.close()

    def obtener_por_paquete_id(self, paquete_id):
        cursor = self.db.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM tickets_despacho WHERE paquete_id = %s", (paquete_id,))
            return cursor.fetchone()
        except Error as e:
            print(f"Error al obtener ticket por paquete: {e}")
            return None
        finally:
            cursor.close()

    def actualizar(self, id, ticket: TicketDespacho):
        cursor = self.db.cursor()
        try:
            cursor.execute(
                """UPDATE tickets_despacho SET paquete_id = %s, numero_ticket = %s, 
                   estado = %s WHERE id = %s""",
                (ticket.paquete_id, ticket.numero_ticket, ticket.estado, id)
            )
            self.db.commit()
            print(f"Ticket {id} actualizado exitosamente")
        except Error as e:
            self.db.rollback()
            print(f"Error al actualizar ticket: {e}")
        finally:
            cursor.close()

    def eliminar(self, id):
        cursor = self.db.cursor()
        try:
            cursor.execute("DELETE FROM tickets_despacho WHERE id = %s", (id,))
            self.db.commit()
            print(f"Ticket {id} eliminado exitosamente")
        except Error as e:
            self.db.rollback()
            print(f"Error al eliminar ticket: {e}")
        finally:
            cursor.close()


        cursor.execute(
            "DELETE FROM usuarios WHERE id=%s",
            (id,)
        )

        self.db.commit()