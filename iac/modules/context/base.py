from iac.core.base import BaseModule
from typing import Any, Dict

class ContextModule(BaseModule):
    def __init__(self, name: str = "context"):
        super().__init__(name)

    async def process(self, input_data: Any, context: Dict[str, Any] = None) -> Any:
        # Lógica de contexto: sintetizar situación
        if context is not None:
            context['last_input'] = input_data
        return input_data
