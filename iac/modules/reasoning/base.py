from iac.core.base import BaseModule, Content, ContentType
from iac.utils.providers import registry
from typing import List, Dict, Any

class ReasoningModule(BaseModule):
    def __init__(self, name: str = "reasoning", provider_name: str = "default"):
        super().__init__(name)
        self.provider = registry.get(provider_name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # Recopilar contexto relevante: historial reciente y planes actuales
        history = context.get("history", []) if context else []

        # Extraer texto de la entrada actual y planes (SYSTEM)
        current_text = [c.data for c in input_content if c.content_type in [ContentType.TEXT, ContentType.SYSTEM]]

        # Opcional: incluir un resumen del historial para dar contexto (últimos 3 elementos por ejemplo)
        history_context = [f"Historial: {h.data}" for h in history[-3:]]

        full_prompt = "\n".join(history_context + current_text)

        if not full_prompt:
            return input_content

        # Generar respuesta lógica / código
        response_text = await self.provider.generate_text(full_prompt, context)

        # Identificar si es código o texto (heurística simple)
        content_type = ContentType.TEXT
        if "```" in response_text:
            content_type = ContentType.CODE

        new_content = Content(data=response_text, content_type=content_type)
        return input_content + [new_content]
