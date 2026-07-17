from iac.core.base import BaseModule, Content, ContentType
from typing import List, Dict, Any

class MemoryModule(BaseModule):
    def __init__(self, name: str = "memory"):
        super().__init__(name)
        self.long_term_storage: List[Content] = []

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # 1. Almacenar nueva información relevante
        for item in input_content:
            if item.content_type in [ContentType.TEXT, ContentType.CODE]:
                # Evitar duplicados simples
                if item.data not in [m.data for m in self.long_term_storage]:
                    self.long_term_storage.append(item)

        # 2. Recuperación básica (Búsqueda por palabras clave simple)
        retrieved_contents = []
        query_texts = [c.data for c in input_content if c.content_type == ContentType.TEXT]

        for query in query_texts:
            keywords = str(query).lower().split()
            for stored in self.long_term_storage:
                # Si alguna palabra clave coincide y no está ya en el input actual
                if any(kw in str(stored.data).lower() for kw in keywords if len(kw) > 3):
                    if stored not in input_content:
                        retrieved_contents.append(Content(
                            data=f"Recuerdo: {stored.data}",
                            content_type=ContentType.SYSTEM,
                            metadata={"source": "memory_retrieval"}
                        ))
                        # Limitar a 2 recuerdos por ciclo para no saturar
                        if len(retrieved_contents) >= 2:
                            break
            if len(retrieved_contents) >= 2:
                break

        return input_content + retrieved_contents
