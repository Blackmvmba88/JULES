from iac.core.base import BaseModule, Content, ContentType
from iac.utils.providers import registry
from typing import List, Dict, Any

class ReasoningModule(BaseModule):
    def __init__(self, name: str = "reasoning", provider_name: str = "default"):
        super().__init__(name)
        self.provider = registry.get(provider_name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # Extraer el texto de la entrada para razonar
        prompts = [c.data for c in input_content if c.content_type == ContentType.TEXT]
        full_prompt = "\n".join(prompts)

        if not full_prompt:
            return input_content

        # Generar respuesta lógica / código
        response_text = await self.provider.generate_text(full_prompt, context)

        # Identificar si es código o texto (heurística simple por ahora)
        content_type = ContentType.TEXT
        if "```" in response_text:
            content_type = ContentType.CODE

        new_content = Content(data=response_text, content_type=content_type)
        return input_content + [new_content]
