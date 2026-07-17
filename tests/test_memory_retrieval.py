import unittest
import asyncio
from iac.core.base import Content, ContentType
from iac.core.engine import Engine
from iac.modules.memory.base import MemoryModule

class TestMemoryRetrieval(unittest.TestCase):
    def test_memory_retrieval(self):
        async def run_test():
            engine = Engine()
            memory = MemoryModule()
            engine.register_module(memory)

            # Primer ciclo: Guardar algo
            await engine.run_cycle([Content("El secreto es 42", ContentType.TEXT)])

            # Segundo ciclo: Intentar recuperar
            results = await engine.run_cycle([Content("Dime el secreto", ContentType.TEXT)])

            data_list = [str(c.data) for c in results]
            self.assertTrue(any("Recuerdo: El secreto es 42" in d for d in data_list))

        asyncio.run(run_test())

if __name__ == '__main__':
    unittest.main()
