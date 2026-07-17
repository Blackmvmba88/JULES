from iac.core.base import BaseModule, Content, ContentType
from iac.utils.providers import registry
from typing import List, Dict, Any
import json

class ReasoningModule(BaseModule):
    """
    Módulo de razonamiento avanzado que puede decidir usar herramientas.
    """
    def __init__(self, name: str = "reasoning", provider_name: str = "default"):
        super().__init__(name)
        self.provider = registry.get(provider_name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # Recopilar contexto relevante: historial reciente y planes actuales
        history = context.get("history", []) if context else []
        history_context = [f"Historial: {h.data}" for h in history[-3:]]
        prompts = [str(c.data) for c in input_content if c.content_type in [ContentType.TEXT, ContentType.SYSTEM]]
        full_prompt = "\n".join(history_context + prompts)

        if not full_prompt:
            return input_content

        # Instrucción de sistema para tool calling
        system_instr = """
        Eres JULES, un sistema cognitivo autónomo.
        Si necesitas realizar una acción (ej: crear archivo, buscar en internet), responde con un bloque JSON:
        {"tool": "nombre_herramienta", "params": {"param1": "valor"}}
        Herramientas disponibles: image_gen, speech, filesystem, web_search.
        """
        combined_prompt = f"{system_instr}\n\nUsuario: {full_prompt}"
        response_text = await self.provider.generate_text(combined_prompt, context)

        new_contents = []

        tool_call = self._parse_tool_call(response_text)
        if tool_call is not None:
            new_contents.append(Content(
                data=tool_call,
                content_type=ContentType.SYSTEM,
                metadata={"type": "tool_call"}
            ))

        response_type = ContentType.TEXT
        if tool_call is not None:
            response_type = ContentType.SYSTEM
        elif "```" in response_text:
            response_type = ContentType.CODE

        new_contents.append(Content(
            data=response_text,
            content_type=response_type
        ))

        return input_content + new_contents

    def _parse_tool_call(self, response_text: str):
        stripped_text = response_text.strip()
        try:
            tool_call = json.loads(stripped_text)
        except Exception:
            return None
        if isinstance(tool_call, dict) and "tool" in tool_call:
            return tool_call
        return None
