from abc import ABC, abstractmethod

class MessageBroker(ABC):

    @abstractmethod
    async def enviar(self, mensaje):
        pass