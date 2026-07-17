from typing import List, Dict, Any, Optional
import uuid

try:
    import chromadb
except ImportError:
    chromadb = None

from iac.core.base import BaseModule, Content, ContentType

class MemoryModule(BaseModule):
    """
    Módulo de memoria persistente basado en ChromaDB.
    Permite almacenamiento y recuperación semántica de información.
    """
    def __init__(self, name: str = "memory", persist_directory: str = "./.iac_memory"):
        super().__init__(name)
        self.long_term_storage: List[Content] = []
        self.client = None
        self.collection = None
        if chromadb is not None:
            self.client = chromadb.PersistentClient(path=persist_directory)
            self.collection = self.client.get_or_create_collection(name="iac_main")

    async def process(self, input_content: List[Content], context: Dict[str, Any] = None) -> List[Content]:
        stored_this_cycle = []
        for item in input_content:
            if item.content_type not in [ContentType.TEXT, ContentType.CODE]:
                continue
            if item.data in [memory.data for memory in self.long_term_storage]:
                continue
            self.long_term_storage.append(item)
            stored_this_cycle.append(item)
            if self.collection is not None:
                self.collection.add(
                    documents=[str(item.data)],
                    metadatas=[{**item.metadata, "type": item.content_type.value}],
                    ids=[str(uuid.uuid4())]
                )

        query_texts = [str(content.data) for content in input_content if content.content_type == ContentType.TEXT]
        recovered_docs = self._retrieve_relevant_docs(query_texts, stored_this_cycle)

        if context is not None and recovered_docs:
            context["relevant_memories"] = recovered_docs

        retrieved_contents = [
            Content(
                data=f"Recuerdo: {doc}",
                content_type=ContentType.SYSTEM,
                metadata={"source": "memory_retrieval"},
            )
            for doc in recovered_docs
        ]
        return input_content + retrieved_contents

    def _retrieve_relevant_docs(self, query_texts: List[str], stored_this_cycle: List[Content]) -> List[str]:
        if not query_texts:
            return []

        if self.collection is not None:
            results = self.collection.query(query_texts=[" ".join(query_texts)], n_results=3)
            documents = results.get("documents", [])
            if documents and documents[0]:
                return [doc for doc in documents[0] if doc not in [str(item.data) for item in stored_this_cycle]]

        retrieved_docs: List[str] = []
        for query in query_texts:
            keywords = [keyword for keyword in query.lower().split() if len(keyword) > 3]
            for stored in self.long_term_storage:
                if stored in stored_this_cycle:
                    continue
                stored_text = str(stored.data)
                if stored_text in retrieved_docs:
                    continue
                if any(keyword in stored_text.lower() for keyword in keywords):
                    retrieved_docs.append(stored_text)
                    if len(retrieved_docs) >= 2:
                        return retrieved_docs
        return retrieved_docs
