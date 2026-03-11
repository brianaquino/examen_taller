from abc import ABC, abstractmethod

class TicketDespachoRepository(ABC):
    """Puerto (interfaz) para el repositorio de tickets de despacho"""

    @abstractmethod
    def crear(self, ticket):
        """Crea un nuevo ticket de despacho"""
        pass

    @abstractmethod
    def obtener_por_id(self, id):
        """Obtiene un ticket por su ID"""
        pass

    @abstractmethod
    def obtener_por_paquete_id(self, paquete_id):
        """Obtiene un ticket por el ID del paquete"""
        pass

    @abstractmethod
    def listar(self):
        """Lista todos los tickets"""
        pass

    @abstractmethod
    def actualizar(self, id, ticket):
        """Actualiza un ticket existente"""
        pass

    @abstractmethod
    def eliminar(self, id):
        """Elimina un ticket"""
        pass
