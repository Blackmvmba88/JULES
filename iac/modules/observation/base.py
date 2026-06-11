from iac.core.base import BaseModule, Content, ContentType
from typing import List, Dict, Any

class ObservationModule(BaseModule):
    def __init__(self, name: str = "observation"):
        super().__init__(name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # En una IAC real, aquí se procesarían cámaras, micrófonos o archivos.
        return input_content

class TextObservationModule(ObservationModule):
    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # Simula la observación de texto
        return input_content
