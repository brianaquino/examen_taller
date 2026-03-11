from abc import ABC, abstractmethod

class PaqueteRepository(ABC):
    """Puerto (interfaz) para el repositorio de paquetes"""

    @abstractmethod
    def crear(self, paquete):
        """Crea un nuevo paquete"""
        pass

    @abstractmethod
    def obtener_por_id(self, id):
        """Obtiene un paquete por su ID"""
        pass

    @abstractmethod
    def listar(self):
        """Lista todos los paquetes"""
        pass

    @abstractmethod
    def actualizar(self, id, paquete):
        """Actualiza un paquete existente"""
        pass

    @abstractmethod
    def eliminar(self, id):
        """Elimina un paquete"""
        pass
