import asyncio
from iac.core.base import BaseModule, Content, ContentType
from typing import List, Dict, Any

class ExecutionModule(BaseModule):
    def __init__(self, name: str = "execution"):
        super().__init__(name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # Identificar fragmentos de código para "programar/ejecutar"
        code_snippets = [c for c in input_content if c.content_type == ContentType.CODE]

        results = []
        for snippet in code_snippets:
            # En un sistema real, esto usaría un sandbox seguro.
            # Aquí simulamos la ejecución.
            execution_result = f"Ejecutando código: {snippet.data[:50]}... [OK]"
            results.append(Content(data=execution_result, content_type=ContentType.SYSTEM))

        return input_content + results
