from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from enum import Enum

class ContentType(Enum):
    TEXT = "text"
    CODE = "code"
    IMAGE = "image"
    AUDIO = "audio"
    VIDEO = "video"
    SYSTEM = "system"

class Content:
    """
    Representa un fragmento de información multimodal dentro del sistema.
    """
    def __init__(self, data: Any, content_type: ContentType, metadata: Optional[Dict[str, Any]] = None):
        self.data = data
        self.content_type = content_type
        self.metadata = metadata or {}

    def __repr__(self):
        return f"Content(type={self.content_type.value}, size={len(str(self.data))})"

class BaseModule(ABC):
    """
    Clase base para todos los módulos de la Inteligencia Artificial Contextual (IAC).
    """

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        """
        Procesa una lista de contenidos dentro de un contexto dado.
        """
        pass

    def __repr__(self):
        return f"<{self.__class__.__name__}(name='{self.name}')>"
