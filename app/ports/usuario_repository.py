from abc import ABC, abstractmethod

class UsuarioRepository(ABC):

    @abstractmethod
    def crear(self, usuario):
        pass

    @abstractmethod
    def actualizar(self, usuario):
        pass

    @abstractmethod
    def eliminar(self, id):
        pass

    @abstractmethod
    def listar(self):
        pass