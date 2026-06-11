from iac.core.base import BaseModule, Content
from typing import List, Dict, Any

class ContextModule(BaseModule):
    def __init__(self, name: str = "context"):
        super().__init__(name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        if context is not None:
            context['active_contents'] = input_content
        return input_content
