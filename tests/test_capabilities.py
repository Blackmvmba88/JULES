import unittest
import asyncio
from iac.core.base import Content, ContentType
from iac.core.engine import Engine
from iac.modules.reasoning.base import ReasoningModule
from iac.modules.image_gen.base import ImageGenerationModule
from iac.modules.speech.base import SpeechModule
from iac.modules.execution.base import ExecutionModule

class TestCapabilities(unittest.TestCase):
    def test_multimodal_cycle(self):
        async def run_test():
            engine = Engine()
            engine.register_module(ReasoningModule())
            engine.register_module(ImageGenerationModule())
            engine.register_module(SpeechModule())
            engine.register_module(ExecutionModule())

            # Entrada: Pedir generar una imagen y algo de código
            input_data = [
                Content("Generar imagen de un bosque", ContentType.TEXT),
                Content("Escribir una función fibonacci en python: ```python def fib(n): ...```", ContentType.TEXT)
            ]

            results = await engine.run_cycle(input_data)

            # Verificar presencia de diferentes tipos de contenido
            types = [c.content_type for c in results]
            self.assertIn(ContentType.IMAGE, types)
            self.assertIn(ContentType.AUDIO, types)
            self.assertIn(ContentType.SYSTEM, types) # Resultado de ejecución de código

        asyncio.run(run_test())

if __name__ == '__main__':
    unittest.main()
