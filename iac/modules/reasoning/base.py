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
        # Extraer texto y memorias recuperadas
        prompts = [c.data for c in input_content if c.content_type in [ContentType.TEXT, ContentType.SYSTEM]]
        full_prompt = "\n".join(prompts)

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

        # Intentar parsear como herramienta
        try:
            if "{" in response_text and "}" in response_text:
                potential_json = response_text[response_text.find("{"):response_text.rfind("}")+1]
                tool_call = json.loads(potential_json)
                if "tool" in tool_call:
                    new_contents.append(Content(
                        data=tool_call,
                        content_type=ContentType.SYSTEM,
                        metadata={"type": "tool_call"}
                    ))
        except Exception:
            pass

        # Añadir la respuesta de texto normal
        new_contents.append(Content(
            data=response_text,
            content_type=ContentType.TEXT if "{" not in response_text else ContentType.SYSTEM
        ))

        return input_content + new_contents
