from iac.core.base import BaseModule, Content, ContentType
from iac.utils.providers import registry
from typing import List, Dict, Any

class SpeechModule(BaseModule):
    def __init__(self, name: str = "speech", provider_name: str = "default"):
        super().__init__(name)
        self.provider = registry.get(provider_name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # Solo convertir a voz el contenido TEXT que NO sea la entrada original (si es posible identificarlo)
        # Una forma simple es ver si el contenido fue añadido después del inicio (asumiendo orden)
        # O filtrar por metadatos si los hubiera.
        # Aquí, vamos a suponer que queremos convertir solo la última respuesta de texto si hay varias.

        text_contents = [c for c in input_content if c.content_type == ContentType.TEXT]

        if not text_contents:
            return input_content

        # Solo convertimos el último mensaje de texto (que suele ser la respuesta del sistema)
        last_text = text_contents[-1]

        # Evitar convertir si es muy corto o parece un comando (opcional)

        audio_data = await self.provider.text_to_speech(str(last_text.data))
        new_content = Content(data=audio_data, content_type=ContentType.AUDIO, metadata={"source": "speech_module"})

        return input_content + [new_content]
