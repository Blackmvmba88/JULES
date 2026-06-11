from iac.core.base import BaseModule, Content, ContentType
from iac.utils.providers import registry
from typing import List, Dict, Any

class ImageGenerationModule(BaseModule):
    def __init__(self, name: str = "image_gen", provider_name: str = "default"):
        super().__init__(name)
        self.provider = registry.get(provider_name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # Buscar intenciones de generación de imagen en el contenido
        image_requests = [c for c in input_content if "generar imagen" in str(c.data).lower()]

        new_contents = []
        for req in image_requests:
            image_data = await self.provider.generate_image(str(req.data))
            new_contents.append(Content(data=image_data, content_type=ContentType.IMAGE))

        return input_content + new_contents
