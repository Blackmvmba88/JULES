from iac.core.base import BaseModule
from typing import Any, Dict

class PlanningModule(BaseModule):
    def __init__(self, name: str = "planning"):
        super().__init__(name)

    async def process(self, input_data: Any, context: Dict[str, Any] = None) -> Any:
        # Lógica de planificación: generar pasos
        return {"plan": ["step1"], "original_data": input_data}
