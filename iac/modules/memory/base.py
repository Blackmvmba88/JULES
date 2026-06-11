from iac.core.base import BaseModule, Content
from typing import List, Dict, Any

class MemoryModule(BaseModule):
    def __init__(self, name: str = "memory"):
        super().__init__(name)
        self.long_term_storage = []

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        for item in input_content:
            self.long_term_storage.append(item)
        return input_content
