from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseModule(ABC):
    """
    Clase base para todos los módulos de la Inteligencia Artificial Contextual (IAC).
    Define la interfaz estándar que cada componente debe implementar.
    """

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    async def process(self, input_data: Any, context: Dict[str, Any] = None) -> Any:
        """
        Procesa los datos de entrada dentro de un contexto dado.
        """
        pass

    def __repr__(self):
        return f"<{self.__class__.__name__}(name='{self.name}')>"
