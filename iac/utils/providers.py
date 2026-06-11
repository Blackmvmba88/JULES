from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from iac.core.base import Content, ContentType

class AIProvider(ABC):
    @abstractmethod
    async def generate_text(self, prompt: str, context: Optional[Dict] = None) -> str:
        pass

    @abstractmethod
    async def generate_image(self, prompt: str) -> Any:
        pass

    @abstractmethod
    async def text_to_speech(self, text: str) -> Any:
        pass

class MockAIProvider(AIProvider):
    """Proveedor simulado para desarrollo y pruebas."""
    async def generate_text(self, prompt: str, context: Optional[Dict] = None) -> str:
        return f"Respuesta simulada para: {prompt}"

    async def generate_image(self, prompt: str) -> Any:
        return f"URL_IMAGEN_SIMULADA_PARA_{prompt}"

    async def text_to_speech(self, text: str) -> Any:
        return b"AUDIO_DATA_SIMULADA"

class ProviderRegistry:
    _instance = None
    _providers = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ProviderRegistry, cls).__new__(cls)
        return cls._instance

    def register(self, name: str, provider: AIProvider):
        self._providers[name] = provider

    def get(self, name: str) -> AIProvider:
        return self._providers.get(name, MockAIProvider())

# Registro por defecto
registry = ProviderRegistry()
registry.register("default", MockAIProvider())
