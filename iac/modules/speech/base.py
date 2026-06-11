from iac.core.base import BaseModule, Content, ContentType
from iac.utils.providers import registry
from typing import List, Dict, Any

class SpeechModule(BaseModule):
    def __init__(self, name: str = "speech", provider_name: str = "default"):
        super().__init__(name)
        self.provider = registry.get(provider_name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # Convertir respuestas de texto a voz para "hablar"
        text_responses = [c for c in input_content if c.content_type == ContentType.TEXT]

        new_contents = []
        for text_content in text_responses:
            audio_data = await self.provider.text_to_speech(str(text_content.data))
            new_contents.append(Content(data=audio_data, content_type=ContentType.AUDIO))

        return input_content + new_contents
