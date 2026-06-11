from iac.core.base import BaseModule, Content, ContentType
from iac.utils.providers import registry
from typing import List, Dict, Any

class LearningModule(BaseModule):
    """
    Módulo de aprendizaje episódico. Extrae lecciones de la experiencia actual.
    """
    def __init__(self, name: str = "learning", provider_name: str = "default"):
        super().__init__(name)
        self.provider = registry.get(provider_name)

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # Solo aprender si hubo una ejecución o interacción significativa
        if not any(c.content_type == ContentType.SYSTEM for c in input_content):
            return input_content

        # Resumir la experiencia y extraer aprendizaje
        summary_prompt = "Resume lo ocurrido en este ciclo y extrae una lección o decisión clave para el futuro."
        all_data = "\n".join([str(c.data) for c in input_content])

        learning_prompt = f"{summary_prompt}\n\nContexto del ciclo:\n{all_data}"
        lesson = await self.provider.generate_text(learning_prompt, context)

        lesson_content = Content(
            data=f"[Lección aprendida]: {lesson}",
            content_type=ContentType.SYSTEM,
            metadata={"type": "episodic_learning"}
        )

        # En una fase real, esto se guardaría de forma especial en ChromaDB.
        # Por ahora, se añade a los contenidos para que el módulo de memoria lo guarde en el siguiente ciclo o al final.
        return input_content + [lesson_content]
