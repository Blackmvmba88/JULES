import os
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from iac.core.base import Content, ContentType

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

try:
    from anthropic import Anthropic
except ImportError:
    Anthropic = None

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
    async def generate_text(self, prompt: str, context: Optional[Dict] = None) -> str:
        return f"Respuesta simulada para: {prompt}"

    async def generate_image(self, prompt: str) -> Any:
        return f"URL_IMAGEN_SIMULADA_PARA_{prompt}"

    async def text_to_speech(self, text: str) -> Any:
        return b"AUDIO_DATA_SIMULADA"

class OpenAIProvider(AIProvider):
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.client = OpenAI(api_key=self.api_key) if OpenAI and self.api_key else None

    async def generate_text(self, prompt: str, context: Optional[Dict] = None) -> str:
        if not self.client:
            return "Error: OpenAI client not configured or API key missing."

        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    async def generate_image(self, prompt: str) -> Any:
        if not self.client: return None
        response = self.client.images.generate(prompt=prompt, n=1, size="1024x1024")
        return response.data[0].url

    async def text_to_speech(self, text: str) -> Any:
        if not self.client: return None
        response = self.client.audio.speech.create(
            model="tts-1",
            voice="alloy",
            input=text
        )
        return response.content

class AnthropicProvider(AIProvider):
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        self.client = Anthropic(api_key=self.api_key) if Anthropic and self.api_key else None

    async def generate_text(self, prompt: str, context: Optional[Dict] = None) -> str:
        if not self.client:
            return "Error: Anthropic client not configured."

        message = self.client.messages.create(
            model="claude-3-5-sonnet-20240620",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )
        return message.content[0].text

    async def generate_image(self, prompt: str) -> Any:
        return "Anthropic does not support native image generation yet."

    async def text_to_speech(self, text: str) -> Any:
        return "Anthropic does not support native TTS yet."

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
registry.register("mock", MockAIProvider())
registry.register("openai", OpenAIProvider())
registry.register("anthropic", AnthropicProvider())
registry.register("default", registry.get("mock")) # Por seguridad
