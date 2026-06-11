import chromadb
from chromadb.config import Settings
from iac.core.base import BaseModule, Content, ContentType
from typing import List, Dict, Any, Optional
import uuid

class MemoryModule(BaseModule):
    """
    Módulo de memoria persistente basado en ChromaDB.
    Permite almacenamiento y recuperación semántica de información.
    """
    def __init__(self, name: str = "memory", persist_directory: str = "./.iac_memory"):
        super().__init__(name)
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(name="iac_main")

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        # 1. Almacenar nuevos contenidos relevantes
        for content in input_content:
            if content.content_type in [ContentType.TEXT, ContentType.CODE]:
                self.collection.add(
                    documents=[str(content.data)],
                    metadatas=[{**content.metadata, "type": content.content_type.value}],
                    ids=[str(uuid.uuid4())]
                )

        # 2. Recuperar contexto relevante si hay texto en la entrada
        text_inputs = [c.data for c in input_content if c.content_type == ContentType.TEXT]
        if text_inputs:
            query_text = " ".join(text_inputs)
            results = self.collection.query(
                query_texts=[query_text],
                n_results=3
            )

            if results['documents'] and results['documents'][0]:
                recovered_docs = results['documents'][0]
                if context is not None:
                    context['relevant_memories'] = recovered_docs

                # Opcionalmente añadir a la lista de contenidos para que otros módulos lo vean
                for doc in recovered_docs:
                    input_content.append(Content(
                        data=f"[Memoria recuperada]: {doc}",
                        content_type=ContentType.SYSTEM,
                        metadata={"source": "long_term_memory"}
                    ))

        return input_content
