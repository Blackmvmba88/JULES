from iac.core.base import BaseModule
from typing import Any, Dict

class MemoryModule(BaseModule):
    def __init__(self, name: str = "memory"):
        super().__init__(name)
        self.storage = []

    async def process(self, input_data: Any, context: Dict[str, Any] = None) -> Any:
        # Lógica de memoria: guardar y recuperar
        self.storage.append(input_data)
        return input_data
