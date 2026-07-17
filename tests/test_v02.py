import unittest
import asyncio
import os
import shutil
import json
from iac.core.base import Content, ContentType
from iac.core.engine import Engine
from iac.modules.memory.base import MemoryModule
from iac.modules.reasoning.base import ReasoningModule
from iac.modules.execution.base import ExecutionModule
from iac.modules.learning.base import LearningModule
from iac.utils.providers import AIProvider, registry

class TestAIProvider(AIProvider):
    async def generate_text(self, prompt: str, context: dict = None) -> str:
        return '{"tool": "filesystem", "params": {"action": "write", "path": "info.txt", "content": "Jules"}}'
    async def generate_image(self, prompt: str): return "img"
    async def text_to_speech(self, text: str): return b"audio"

class TestV02(unittest.TestCase):
    def setUp(self):
        self.test_db = "./.test_iac_memory"
        if os.path.exists(self.test_db):
            shutil.rmtree(self.test_db)
        registry.register("test_p", TestAIProvider())

    def test_full_v02_cycle(self):
        async def run_test():
            engine = Engine()
            engine.register_module(MemoryModule(name="memory", persist_directory=self.test_db))
            engine.register_module(ReasoningModule(name="reasoning", provider_name="test_p"))
            engine.register_module(ExecutionModule(name="execution"))
            engine.register_module(LearningModule(name="learning", provider_name="test_p"))

            input_content = [Content("dummy", ContentType.TEXT)]
            results = await engine.run_cycle(input_content)

            self.assertTrue(os.path.exists("info.txt"), "El archivo info.txt debería existir")

            if os.path.exists("info.txt"):
                os.remove("info.txt")

        asyncio.run(run_test())

if __name__ == '__main__':
    unittest.main()
