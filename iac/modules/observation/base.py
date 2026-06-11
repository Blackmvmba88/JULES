from iac.core.base import BaseModule
from typing import Any, Dict

class ObservationModule(BaseModule):
    def __init__(self, name: str = "observation"):
        super().__init__(name)

    async def process(self, input_data: Any, context: Dict[str, Any] = None) -> Any:
        # Lógica de observación: transformar datos brutos en percepciones
        return {"observation": input_data}
