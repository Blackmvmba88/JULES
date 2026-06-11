from iac.core.base import BaseModule, Content, ContentType
from typing import List, Dict, Any

class PlanningModule(BaseModule):
    def __init__(self, name: str = "planning"):
        super().__init__(name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # Generar un plan basado en los contenidos y el contexto
        plan_content = Content(
            data="Plan: Procesar entrada, razonar y ejecutar.",
            content_type=ContentType.SYSTEM,
            metadata={"step": "planning"}
        )
        return input_content + [plan_content]
