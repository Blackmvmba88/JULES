from iac.core.base import BaseModule, Content
from typing import List, Dict, Any

class LearningModule(BaseModule):
    def __init__(self, name: str = "learning"):
        super().__init__(name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        return input_content
